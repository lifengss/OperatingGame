"""
软件产品运营模拟经营游戏 - 后端入口
FastAPI + SQLite
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import account, character, task, product

app = FastAPI(
    title="运营游戏 API",
    description="软件产品运营模拟经营游戏后端服务",
    version="1.0.0"
)

# CORS 配置，允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发环境允许所有来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(account.router, prefix="/api")
app.include_router(character.router, prefix="/api")
app.include_router(task.router, prefix="/api")
app.include_router(product.router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "软件产品运营模拟经营游戏 API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
