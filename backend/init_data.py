"""
初始化数据库数据
创建4款产品和新手村任务
"""
from app.database import SessionLocal, engine, Base
from app.models import Product, TaskTemplate, Character, Account, ProductData, TaskInstance, init_db

# 导入所有模型以确保关系配置正确
import app.models


def init_products():
    """初始化4款核心产品"""
    db = SessionLocal()
    
    products = [
        {
            "code": "KOS",
            "name": "KOS 云操作系统",
            "description": "自主研发的服务器操作系统，支持x86、ARM等主流架构，具备稳定可靠、高效软硬协同、全天候运维、安全可信等特性，广泛应用于政务、金融、通信等多行业。受众为中小企业IT部门、系统运维人员。",
            "difficulty": 2
        },
        {
            "code": "CLAW",
            "name": "ClawManager",
            "description": "企业级OpenClaw管理工具，面向企业团队、研发部门，可统一管理OpenClaw和Linux桌面运行时，提供用户管理、资源配额控制、安全访问、AI网关治理等核心功能。",
            "difficulty": 3
        },
        {
            "code": "AI",
            "name": "AIStation 大规模集群管理软件",
            "description": "面向企业AI研发部门、科研机构，用于大规模AI集群的部署、管理与调度，支持多框架适配、资源精细化管控。",
            "difficulty": 4
        },
        {
            "code": "EPAI",
            "name": "EPAI 大模型应用开发平台",
            "description": "面向AI开发者、科技企业研发部门，提供大模型训练、部署、应用开发全流程支持，主打高效赋能、低代码开发。",
            "difficulty": 5
        }
    ]
    
    for p in products:
        existing = db.query(Product).filter(Product.code == p["code"]).first()
        if not existing:
            product = Product(**p)
            db.add(product)
    
    db.commit()
    print("✅ 4款产品初始化完成")
    db.close()


def init_tutorial_tasks():
    """初始化新手村任务"""
    db = SessionLocal()
    
    tutorial_tasks = [
        {
            "id": 1,
            "title": "产品认知",
            "description": "了解4款核心产品的定位、受众和核心目标。\n\n📦 产品列表：\n1. KOS 云操作系统 - 中小企业IT部门\n2. ClawManager - 企业IT管理员、研发团队\n3. AIStation - AI研发部门、科研机构\n4. EPAI - AI开发者、科技企业\n\n🎯 任务目标：熟悉各产品特点，为后续运营做准备。",
            "task_type": "tutorial",
            "product_code": None,
            "difficulty": 1,
            "reward_budget": 100,
            "reward_exp": 15,
            "reward_points": 10,
            "bonus_decision": 5,
            "bonus_insight": 0,
            "bonus_coordination": 0,
            "bonus_resource": 0
        },
        {
            "id": 2,
            "title": "基础操作",
            "description": "进入运营操作台，选择 KOS 云操作系统，撰写1条推广文案。\n\n📝 文案要求：\n- 突出 KOS 的稳定可靠特点\n- 提及 CentOS 平滑迁移优势\n- 可参考模板或自由发挥\n\n🎯 完成后解锁：基础运营工具",
            "task_type": "tutorial",
            "product_code": "KOS",
            "difficulty": 2,
            "reward_budget": 150,
            "reward_exp": 20,
            "reward_points": 15,
            "bonus_decision": 0,
            "bonus_insight": 5,
            "bonus_coordination": 0,
            "bonus_resource": 0
        },
        {
            "id": 3,
            "title": "反馈查看",
            "description": "查看系统模拟的反馈数据，理解用户需求。\n\n📊 反馈内容：\n用户关注点：\n- 迁移难度和成本\n- 技术支持响应速度\n- 与现有系统的兼容性\n\n🎯 任务目标：根据反馈调整1处文案",
            "task_type": "tutorial",
            "product_code": "KOS",
            "difficulty": 3,
            "reward_budget": 200,
            "reward_exp": 25,
            "reward_points": 20,
            "bonus_decision": 0,
            "bonus_insight": 0,
            "bonus_coordination": 0,
            "bonus_resource": 5
        },
        {
            "id": 4,
            "title": "新手总结",
            "description": "完成前3个任务后，系统生成新手总结。\n\n📋 总结内容：\n- 操作亮点回顾\n- 改进建议\n- 后续任务指引\n\n🎁 新手村完成奖励：\n- 预算翻倍\n- 解锁核心运营阶段\n- 获得新手专属称号",
            "task_type": "tutorial",
            "product_code": None,
            "difficulty": 4,
            "reward_budget": 300,
            "reward_exp": 40,
            "reward_points": 30,
            "bonus_decision": 5,
            "bonus_insight": 5,
            "bonus_coordination": 5,
            "bonus_resource": 5
        }
    ]
    
    for task in tutorial_tasks:
        existing = db.query(TaskTemplate).filter(TaskTemplate.id == task["id"]).first()
        if not existing:
            template = TaskTemplate(**task)
            db.add(template)
    
    db.commit()
    print("✅ 新手村4个任务初始化完成")
    db.close()


def init_daily_tasks():
    """初始化日常任务"""
    db = SessionLocal()
    
    daily_tasks = [
        # KOS 日常任务
        {
            "title": "KOS 日常推广",
            "description": "发布 KOS 系统运维小技巧或推广内容",
            "task_type": "daily",
            "product_code": "KOS",
            "difficulty": 1,
            "reward_budget": 80,
            "reward_exp": 10,
            "reward_points": 5,
            "bonus_decision": 1,
            "bonus_insight": 0,
            "bonus_coordination": 0,
            "bonus_resource": 0
        },
        # CLAW 日常任务
        {
            "title": "ClawManager 功能推广",
            "description": "整理并发布 ClawManager 核心功能介绍",
            "task_type": "daily",
            "product_code": "CLAW",
            "difficulty": 2,
            "reward_budget": 100,
            "reward_exp": 15,
            "reward_points": 10,
            "bonus_decision": 1,
            "bonus_insight": 1,
            "bonus_coordination": 0,
            "bonus_resource": 0
        },
        # AI 日常任务
        {
            "title": "AIStation 技术文章",
            "description": "撰写 AIStation 核心优势技术短文",
            "task_type": "daily",
            "product_code": "AI",
            "difficulty": 3,
            "reward_budget": 120,
            "reward_exp": 20,
            "reward_points": 15,
            "bonus_decision": 1,
            "bonus_insight": 2,
            "bonus_coordination": 0,
            "bonus_resource": 0
        },
        # EPAI 日常任务
        {
            "title": "EPAI 开发者教程",
            "description": "制作 EPAI 平台开发流程简易教程",
            "task_type": "daily",
            "product_code": "EPAI",
            "difficulty": 4,
            "reward_budget": 150,
            "reward_exp": 25,
            "reward_points": 20,
            "bonus_decision": 2,
            "bonus_insight": 2,
            "bonus_coordination": 0,
            "bonus_resource": 0
        }
    ]
    
    for task in daily_tasks:
        # 检查是否已存在
        existing = db.query(TaskTemplate).filter(
            TaskTemplate.title == task["title"]
        ).first()
        if not existing:
            template = TaskTemplate(**task)
            db.add(template)
    
    db.commit()
    print("✅ 日常任务初始化完成")
    db.close()


def main():
    """主函数"""
    print("[START] Initializing database...")
    
    # 创建所有表
    init_db()
    print("[OK] Database tables created")
    
    # 初始化数据
    init_products()
    init_tutorial_tasks()
    init_daily_tasks()
    
    print("\n[SUCCESS] Database initialization complete!")
    print("\n[INFO] Database contents:")
    print("   - 4 products: KOS, ClawManager, AIStation, EPAI")
    print("   - 4 tutorial tasks")
    print("   - 4 daily tasks")


if __name__ == "__main__":
    main()
