"""
任务相关 API
任务列表、接取任务、提交任务
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import random

from ..database import get_db
from ..models import Character, TaskTemplate, TaskInstance, ProductData
from ..schemas import TaskTemplateResponse, TaskSubmitRequest, TaskSubmitResponse
from ..auth import get_current_account_id

router = APIRouter(prefix="/task", tags=["任务"])


@router.get("/available", response_model=list[TaskTemplateResponse])
async def get_available_tasks(
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取可接取的任务列表"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    # 获取当前职位可接的任务
    # 新手村未完成：只显示新手村任务
    # 新手村已完成：显示日常任务
    query = db.query(TaskTemplate).filter(TaskTemplate.is_active == True)
    
    if not character.tutorial_completed:
        # 新手村任务
        query = query.filter(TaskTemplate.task_type == "tutorial")
    else:
        # 非新手村任务
        query = query.filter(TaskTemplate.task_type != "tutorial")
    
    tasks = query.all()
    return tasks


@router.get("/tutorial")
async def get_tutorial_tasks(
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取新手村任务（4个任务）"""
    tasks = db.query(TaskTemplate).filter(
        TaskTemplate.task_type == "tutorial",
        TaskTemplate.is_active == True
    ).order_by(TaskTemplate.id).all()
    
    character = db.query(Character).filter(Character.account_id == account_id).first()
    current_step = character.tutorial_step if character else 0
    
    # 标记每个任务的状态
    task_list = []
    for task in tasks:
        task_dict = {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "task_type": task.task_type,
            "step": task.difficulty,  # 用 difficulty 存储任务步骤
            "status": "completed" if task.difficulty <= current_step else ("current" if task.difficulty == current_step + 1 else "locked")
        }
        task_list.append(task_dict)
    
    return {
        "current_step": current_step,
        "tasks": task_list
    }


@router.post("/accept/{template_id}")
async def accept_task(
    template_id: int,
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """接取任务"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    # 检查任务模板是否存在
    template = db.query(TaskTemplate).filter(TaskTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="任务不存在")
    
    # 检查是否已接取
    existing = db.query(TaskInstance).filter(
        TaskInstance.character_id == character.id,
        TaskInstance.template_id == template_id,
        TaskInstance.status.in_(["pending", "in_progress"])
    ).first()
    
    if existing:
        return {"task_id": existing.id, "status": existing.status}
    
    # 创建任务实例
    task_instance = TaskInstance(
        character_id=character.id,
        template_id=template_id,
        status="in_progress"
    )
    db.add(task_instance)
    db.commit()
    db.refresh(task_instance)
    
    return {
        "task_id": task_instance.id,
        "status": "in_progress",
        "title": template.title,
        "description": template.description,
        "reward_budget": template.reward_budget
    }


@router.post("/submit", response_model=TaskSubmitResponse)
async def submit_task(
    submit_data: TaskSubmitRequest,
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """提交任务"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    # 获取任务实例
    task_instance = db.query(TaskInstance).filter(
        TaskInstance.id == submit_data.task_id,
        TaskInstance.character_id == character.id
    ).first()
    
    if not task_instance:
        raise HTTPException(status_code=404, detail="任务不存在")
    
    if task_instance.status == "completed":
        raise HTTPException(status_code=400, detail="任务已完成")
    
    # 获取任务模板
    template = db.query(TaskTemplate).filter(TaskTemplate.id == task_instance.template_id).first()
    
    # 更新任务实例
    task_instance.channel_choice = submit_data.channel_choice
    task_instance.content_design = submit_data.content_design
    task_instance.budget_allocation = submit_data.budget_allocation
    task_instance.status = "completed"
    task_instance.submitted_at = datetime.utcnow()
    
    # 计算评分（简化版：基于文案长度 + 预算分配合理性）
    score = calculate_task_score(submit_data, template)
    task_instance.score = score
    
    # 生成反馈
    feedback = generate_feedback(score, template, submit_data.channel_choice)
    task_instance.feedback = feedback
    
    # 发放奖励
    if not task_instance.reward_granted:
        character.budget += template.reward_budget
        character.job_exp += template.reward_exp
        character.feedback_points += template.reward_points
        
        # 属性提升
        character.decision_power += template.bonus_decision
        character.insight += template.bonus_insight
        character.coordination += template.bonus_coordination
        character.resource_mgmt += template.bonus_resource
        
        task_instance.reward_granted = True
        
        # 更新新手村进度
        if template.task_type == "tutorial":
            if task_instance.character.tutorial_step < template.difficulty:
                task_instance.character.tutorial_step = template.difficulty
                if template.difficulty >= 4:
                    task_instance.character.tutorial_completed = True
                    character.budget *= 2  # 新手村完成奖励
        
        # 更新产品数据
        if template.product_code:
            product_data = db.query(ProductData).filter(
                ProductData.character_id == character.id,
                ProductData.product_code == template.product_code
            ).first()
            if product_data:
                product_data.task_completed += 1
                # 根据难度提升指标
                increase = template.difficulty * 2
                product_data.penetration = min(100, product_data.penetration + increase * 0.3)
                product_data.recognition = min(100, product_data.recognition + increase * 0.3)
                product_data.activity = min(100, product_data.activity + increase * 0.4)
    
    db.commit()
    
    return TaskSubmitResponse(
        success=True,
        score=score,
        feedback=feedback,
        reward_budget=template.reward_budget,
        reward_exp=template.reward_exp,
        reward_points=template.reward_points,
        bonus_decision=template.bonus_decision,
        bonus_insight=template.bonus_insight
    )


def calculate_task_score(submit_data: TaskSubmitRequest, template: TaskTemplate) -> int:
    """计算任务评分（0-100）"""
    score = 50  # 基础分
    
    # 文案长度加分（越长越详细越好）
    content_length = len(submit_data.content_design)
    if content_length > 100:
        score += min(20, (content_length - 100) // 50)
    elif content_length > 50:
        score += 10
    else:
        score -= 10
    
    # 预算分配合理性
    if template.reward_budget > 0:
        budget_ratio = submit_data.budget_allocation / template.reward_budget
        if 0.5 <= budget_ratio <= 1.5:
            score += 20  # 预算分配合理
        elif 0.3 <= budget_ratio <= 2.0:
            score += 10
        else:
            score -= 10  # 预算分配不合理
    
    # 渠道匹配度（简化判断）
    product_channel_match = {
        "KOS": ["wechat", "enterprise_forum"],
        "CLAW": ["wechat", "enterprise_forum", "tech_blog"],
        "AI": ["tech_blog", "academic_forum"],
        "EPAI": ["dev_community", "tech_blog"]
    }
    
    if template.product_code in product_channel_match:
        if submit_data.channel_choice in product_channel_match[template.product_code]:
            score += 10
    
    return max(0, min(100, score))


def generate_feedback(score: int, template: TaskTemplate, channel: str) -> str:
    """生成任务反馈"""
    feedbacks = {
        "excellent": ["做得很好！", "优秀！", "完美！"],
        "good": ["不错！", "很好！", "继续保持！"],
        "average": ["还可以", "有进步空间", "注意细节"],
        "poor": ["需要改进", "继续加油", "多参考优秀案例"]
    }
    
    if score >= 90:
        level = "excellent"
    elif score >= 70:
        level = "good"
    elif score >= 50:
        level = "average"
    else:
        level = "poor"
    
    prefix = random.choice(feedbacks[level])
    
    # 额外建议
    suggestions = []
    if score < 70:
        suggestions.append("建议完善文案内容，突出产品核心优势")
    if score < 50:
        suggestions.append("注意预算分配的合理性")
    if channel in ["wechat", "enterprise_forum"]:
        suggestions.append("企业渠道更适合专业、简洁的推广内容")
    
    suggestion = " ".join(suggestions) if suggestions else "整体表现不错！"
    
    return f"{prefix} 评分：{score}分。{suggestion}"


@router.get("/history")
async def get_task_history(
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取任务历史"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    instances = db.query(TaskInstance).filter(
        TaskInstance.character_id == character.id,
        TaskInstance.status == "completed"
    ).order_by(TaskInstance.submitted_at.desc()).limit(20).all()
    
    history = []
    for instance in instances:
        template = db.query(TaskTemplate).filter(TaskTemplate.id == instance.template_id).first()
        history.append({
            "id": instance.id,
            "title": template.title if template else "未知任务",
            "score": instance.score,
            "feedback": instance.feedback,
            "submitted_at": instance.submitted_at.isoformat() if instance.submitted_at else None
        })
    
    return history
