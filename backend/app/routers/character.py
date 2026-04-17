"""
角色相关 API
获取角色信息、属性提升、职位晋升
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Character, Account
from ..schemas import CharacterResponse, CharacterUpdate
from ..auth import get_current_account_id

router = APIRouter(prefix="/character", tags=["角色"])


@router.get("/me", response_model=CharacterResponse)
async def get_my_character(
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取当前登录账号的角色信息"""
    # 通过 account_id 查找账号，再找角色
    account = db.query(Account).filter(Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="账号不存在")
    
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    return character


@router.put("/me", response_model=CharacterResponse)
async def update_my_character(
    update_data: CharacterUpdate,
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """更新角色信息（昵称、头像）"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    if update_data.nickname:
        character.nickname = update_data.nickname
    if update_data.avatar:
        character.avatar = update_data.avatar
    
    db.commit()
    db.refresh(character)
    
    return character


@router.post("/complete-tutorial-step")
async def complete_tutorial_step(
    step: int,
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """完成新手村步骤"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    # 更新新手村进度
    if step > character.tutorial_step:
        character.tutorial_step = step
        
        # 第4步完成后，标记新手村完成
        if step >= 4:
            character.tutorial_completed = True
            # 新手村完成奖励：预算翻倍
            character.budget = character.budget * 2
    
    db.commit()
    
    return {
        "success": True,
        "tutorial_step": character.tutorial_step,
        "tutorial_completed": character.tutorial_completed
    }


@router.get("/job-level")
async def get_job_level_info(account_id: int = Depends(get_current_account_id)):
    """获取职位等级信息"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    # 职位等级定义
    job_levels = {
        "specialist": {"name": "运营专员", "exp_required": 0},
        "supervisor": {"name": "运营主管", "exp_required": 100},
        "manager": {"name": "运营经理", "exp_required": 300},
        "director": {"name": "运营总监", "exp_required": 600},
        "vp": {"name": "副总裁", "exp_required": 1000},
    }
    
    current = job_levels.get(character.job_level, job_levels["specialist"])
    
    # 找下一个职位
    level_order = ["specialist", "supervisor", "manager", "director", "vp"]
    current_index = level_order.index(character.job_level) if character.job_level in level_order else 0
    next_level = level_order[current_index + 1] if current_index < len(level_order) - 1 else None
    next_info = job_levels.get(next_level) if next_level else None
    
    return {
        "current_level": character.job_level,
        "current_name": current["name"],
        "current_exp": character.job_exp,
        "exp_required": current["exp_required"],
        "next_level": next_level,
        "next_name": next_info["name"] if next_info else None,
        "next_exp_required": next_info["exp_required"] if next_info else None
    }
