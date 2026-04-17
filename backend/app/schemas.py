"""
Pydantic 模型 - 请求/响应数据验证
"""
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ========== 账号相关 ==========

class AccountCreate(BaseModel):
    username: str
    password: str
    email: Optional[str] = None


class AccountLogin(BaseModel):
    username: str
    password: str


class AccountResponse(BaseModel):
    account_id: int
    username: str
    is_guest: bool
    access_token: str


# ========== 角色相关 ==========

class CharacterCreate(BaseModel):
    nickname: Optional[str] = "新员工"
    avatar: Optional[str] = "/images/role/female2_head.png"


class CharacterResponse(BaseModel):
    id: int
    nickname: str
    avatar: str
    job_level: str
    job_exp: int
    budget: int
    feedback_points: int
    tutorial_completed: bool
    tutorial_step: int
    
    # 属性
    decision_power: int
    insight: int
    coordination: int
    resource_mgmt: int
    stress_resist: int
    
    class Config:
        from_attributes = True


class CharacterUpdate(BaseModel):
    nickname: Optional[str] = None
    avatar: Optional[str] = None


# ========== 产品相关 ==========

class ProductResponse(BaseModel):
    id: int
    code: str
    name: str
    description: Optional[str]
    difficulty: int
    
    class Config:
        from_attributes = True


class ProductDataResponse(BaseModel):
    product_code: str
    product_name: str
    penetration: float
    recognition: float
    activity: float
    market_share: float
    task_completed: int


# ========== 任务相关 ==========

class TaskTemplateResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    task_type: str
    product_code: Optional[str]
    difficulty: int
    reward_budget: int
    reward_exp: int
    
    class Config:
        from_attributes = True


class TaskSubmitRequest(BaseModel):
    task_id: int
    channel_choice: str
    content_design: str
    budget_allocation: int


class TaskSubmitResponse(BaseModel):
    success: bool
    score: int
    feedback: str
    reward_budget: int
    reward_exp: int
    reward_points: int
    
    # 属性提升
    bonus_decision: int
    bonus_insight: int


# ========== 打卡相关 ==========

class CheckinStatusResponse(BaseModel):
    today_checked_in: bool
    is_workday: bool
    current_streak: int
    recent_checkins: list


class CheckinResponse(BaseModel):
    success: bool
    message: str
    reward: int
    streak_days: int
