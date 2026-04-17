"""
数据模型 - 数据库表定义
"""
from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class Account(Base):
    """账号表"""
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(100), unique=True, nullable=True)
    is_guest = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关联角色
    character = relationship("Character", back_populates="account", uselist=False)


class Character(Base):
    """角色表"""
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), unique=True)
    
    # 角色信息
    nickname = Column(String(50), default="新员工")
    avatar = Column(String(100), default="/images/role/female2_head.png")  # 默认游客头像
    
    # 职位与经验
    job_level = Column(String(20), default="specialist")  # specialist/supervisor/manager/director/vp
    job_exp = Column(Integer, default=0)
    
    # 核心属性
    decision_power = Column(Integer, default=10)      # 决策力
    insight = Column(Integer, default=10)            # 洞察力
    coordination = Column(Integer, default=10)        # 统筹力
    resource_mgmt = Column(Integer, default=10)       # 资源管理力
    stress_resist = Column(Integer, default=10)        # 抗压能力
    
    # 资源
    budget = Column(Integer, default=1000)           # 运营币
    feedback_points = Column(Integer, default=0)      # 反馈积分
    
    # 新手村进度
    tutorial_completed = Column(Boolean, default=False)
    tutorial_step = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关联
    account = relationship("Account", back_populates="character")
    product_data = relationship("ProductData", back_populates="character")
    task_instances = relationship("TaskInstance", back_populates="character")


class Product(Base):
    """产品表（4款核心产品）"""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True)  # KOS/CLAW/AI/EPAI
    name = Column(String(100), nullable=False)
    description = Column(Text)
    difficulty = Column(Integer, default=2)  # 1-5 星难度
    created_at = Column(DateTime, default=datetime.utcnow)

    # 关联
    product_data_list = relationship("ProductData", back_populates="product")


class ProductData(Base):
    """玩家产品数据（每个玩家的每款产品进度）"""
    __tablename__ = "product_data"

    id = Column(Integer, primary_key=True, index=True)
    character_id = Column(Integer, ForeignKey("characters.id"))
    product_code = Column(String(50), ForeignKey("products.code"))
    
    # 核心指标（0-100）
    penetration = Column(Float, default=0)   # 渗透率
    recognition = Column(Float, default=0)    # 认可度
    activity = Column(Float, default=0)       # 活跃度
    market_share = Column(Float, default=0)   # 市场占有率
    
    # 任务完成数
    task_completed = Column(Integer, default=0)
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关联
    character = relationship("Character", back_populates="product_data")
    product = relationship("Product", back_populates="product_data_list")


class TaskTemplate(Base):
    """任务模板（新手村 + 产品梯度任务）"""
    __tablename__ = "task_templates"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    
    # 任务类型：tutorial（新手指引）/ daily（日常）/ advanced（进阶）/ high（高阶）
    task_type = Column(String(20), default="daily")
    
    # 关联产品
    product_code = Column(String(50), ForeignKey("products.code"), nullable=True)
    
    # 难度等级
    difficulty = Column(Integer, default=1)
    
    # 奖励
    reward_budget = Column(Integer, default=100)
    reward_exp = Column(Integer, default=10)
    reward_points = Column(Integer, default=0)
    
    # 属性加成（完成任务后提升）
    bonus_decision = Column(Integer, default=0)
    bonus_insight = Column(Integer, default=0)
    bonus_coordination = Column(Integer, default=0)
    bonus_resource = Column(Integer, default=0)
    
    # 解锁条件
    unlock_level = Column(String(20), default="specialist")
    unlock_product_task = Column(Integer, nullable=True)
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class TaskInstance(Base):
    """任务实例（玩家接取的任务）"""
    __tablename__ = "task_instances"

    id = Column(Integer, primary_key=True, index=True)
    character_id = Column(Integer, ForeignKey("characters.id"))
    template_id = Column(Integer, ForeignKey("task_templates.id"))
    
    # 状态
    status = Column(String(20), default="pending")
    
    # 玩家提交的决策
    channel_choice = Column(String(50))
    content_design = Column(Text)
    budget_allocation = Column(Integer)
    
    # 评分与反馈
    score = Column(Integer, nullable=True)
    feedback = Column(Text, nullable=True)
    
    # 奖励发放
    reward_granted = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    submitted_at = Column(DateTime, nullable=True)

    # 关联
    character = relationship("Character", back_populates="task_instances")


class DailyCheckin(Base):
    """每日打卡记录"""
    __tablename__ = "daily_checkins"

    id = Column(Integer, primary_key=True, index=True)
    character_id = Column(Integer, ForeignKey("characters.id"))
    checkin_date = Column(String(10))  # 日期格式：YYYY-MM-DD
    streak_days = Column(Integer, default=1)  # 连续打卡天数
    reward = Column(Integer, default=50)
    
    created_at = Column(DateTime, default=datetime.utcnow)


# 初始化数据库表
def init_db():
    """初始化数据库，创建所有表"""
    from .database import engine
    Base.metadata.create_all(bind=engine)
