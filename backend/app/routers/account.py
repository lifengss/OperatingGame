"""
账号相关 API
注册、登录、游客模式
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
import secrets

from ..database import get_db
from ..models import Account, Character, Product, ProductData
from ..schemas import AccountCreate, AccountLogin, AccountResponse, CharacterResponse
from ..auth import (
    get_password_hash, verify_password, create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES, get_current_account_id
)

router = APIRouter(prefix="/account", tags=["账号"])


@router.post("/register", response_model=AccountResponse)
async def register(account_data: AccountCreate, db: Session = Depends(get_db)):
    """注册新账号"""
    # 检查用户名是否已存在
    if db.query(Account).filter(Account.username == account_data.username).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名已存在"
        )
    
    # 创建账号
    account = Account(
        username=account_data.username,
        password_hash=get_password_hash(account_data.password),
        email=account_data.email,
        is_guest=False
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    
    # 创建角色
    character = Character(
        account_id=account.id,
        nickname=account_data.username,
        avatar="/images/role/female2_head.png"
    )
    db.add(character)
    
    # 初始化产品数据（4款产品）
    products = db.query(Product).all()
    for product in products:
        product_data = ProductData(
            character_id=character.id,
            product_code=product.code
        )
        db.add(product_data)
    
    db.commit()
    
    # 生成 Token
    access_token = create_access_token(
        data={"sub": account.id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return AccountResponse(
        account_id=account.id,
        username=account.username,
        is_guest=account.is_guest,
        access_token=access_token
    )


@router.post("/login", response_model=AccountResponse)
async def login(login_data: AccountLogin, db: Session = Depends(get_db)):
    """账号登录"""
    account = db.query(Account).filter(Account.username == login_data.username).first()
    
    if not account or not verify_password(login_data.password, account.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误"
        )
    
    if not account.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="账号已被禁用"
        )
    
    # 生成 Token
    access_token = create_access_token(
        data={"sub": account.id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return AccountResponse(
        account_id=account.id,
        username=account.username,
        is_guest=account.is_guest,
        access_token=access_token
    )


@router.post("/guest", response_model=AccountResponse)
async def guest_login(db: Session = Depends(get_db)):
    """游客快速体验（自动创建临时账号）"""
    # 生成随机用户名
    guest_username = f"guest_{secrets.token_hex(4)}"
    
    # 创建游客账号
    account = Account(
        username=guest_username,
        password_hash=get_password_hash(secrets.token_hex(16)),
        is_guest=True
    )
    db.add(account)
    db.commit()
    db.refresh(account)
    
    # 创建角色
    character = Character(
        account_id=account.id,
        nickname="游客",
        avatar="/images/role/female2_head.png"  # 默认使用 female2 头像
    )
    db.add(character)
    
    # 初始化产品数据
    products = db.query(Product).all()
    for product in products:
        product_data = ProductData(
            character_id=character.id,
            product_code=product.code
        )
        db.add(product_data)
    
    db.commit()
    
    # 生成 Token
    access_token = create_access_token(
        data={"sub": account.id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return AccountResponse(
        account_id=account.id,
        username=account.username,
        is_guest=account.is_guest,
        access_token=access_token
    )
