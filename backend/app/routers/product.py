"""
产品相关 API
产品列表、玩家产品数据
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Product, ProductData, Character
from ..schemas import ProductResponse, ProductDataResponse
from ..auth import get_current_account_id

router = APIRouter(prefix="/product", tags=["产品"])


@router.get("/all", response_model=list[ProductResponse])
async def get_all_products(db: Session = Depends(get_db)):
    """获取所有产品列表"""
    products = db.query(Product).all()
    return products


@router.get("/my", response_model=list[ProductDataResponse])
async def get_my_products(
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取当前玩家的产品数据"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    product_data_list = db.query(ProductData).filter(
        ProductData.character_id == character.id
    ).all()
    
    result = []
    for pd in product_data_list:
        product = db.query(Product).filter(Product.code == pd.product_code).first()
        result.append(ProductDataResponse(
            product_code=pd.product_code,
            product_name=product.name if product else pd.product_code,
            penetration=pd.penetration,
            recognition=pd.recognition,
            activity=pd.activity,
            market_share=pd.market_share,
            task_completed=pd.task_completed
        ))
    
    return result


@router.get("/{product_code}")
async def get_product_detail(
    product_code: str,
    account_id: int = Depends(get_current_account_id),
    db: Session = Depends(get_db)
):
    """获取产品详情"""
    character = db.query(Character).filter(Character.account_id == account_id).first()
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    product = db.query(Product).filter(Product.code == product_code).first()
    if not product:
        raise HTTPException(status_code=404, detail="产品不存在")
    
    product_data = db.query(ProductData).filter(
        ProductData.character_id == character.id,
        ProductData.product_code == product_code
    ).first()
    
    return {
        "product": ProductResponse.model_validate(product),
        "data": ProductDataResponse(
            product_code=product_data.product_code,
            product_name=product.name,
            penetration=product_data.penetration,
            recognition=product_data.recognition,
            activity=product_data.activity,
            market_share=product_data.market_share,
            task_completed=product_data.task_completed
        ) if product_data else None
    }
