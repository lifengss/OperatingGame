# 软件产品运营模拟经营游戏

![Game Banner](img/office_bg1.png)

一款基于真实软件产品运营场景的模拟经营游戏。从运营专员到运营副总裁，通过完成各种运营任务，提升产品指标，积累运营经验。

## 🎮 游戏简介

**背景设定**：你将扮演一名软件公司的运营专员，通过完成各种运营任务（如：文案撰写、渠道推广、数据分析等），提升产品DAU、收入等核心指标，最终晋升为运营副总裁。

**核心玩法**：
- 完成运营任务获取经验和金币
- 合理分配预算，平衡多款产品发展
- 提升决策力、洞察力、协调力等属性
- 晋升职位，解锁更多高级任务

## 📦 包含产品

| 产品 | 类型 | 定位 |
|------|------|------|
| KOS云操作系统 | 操作系统 | 核心产品，流量入口 |
| ClawManager | 效率工具 | 提升效率，付费转化 |
| AIStation | AI平台 | 技术前沿，探索新领域 |
| EPAI大模型 | 大模型服务 | 高端服务，企业客户 |

## 🛠️ 技术栈

**前端**：
- Vue 3 + TypeScript
- Vite (构建工具)
- Pinia (状态管理)
- Vue Router (路由)

**后端**：
- Python FastAPI
- SQLAlchemy (ORM)
- SQLite (数据库)

## 🚀 快速开始

### 环境要求

- Node.js 18+
- Python 3.10+
- npm 或 yarn

### 安装步骤

```bash
# 1. 克隆项目
git clone https://github.com/lifengss/OperatingGame.git
cd OperatingGame

# 2. 安装后端依赖
cd backend
pip install fastapi uvicorn sqlalchemy pydantic python-jose passlib bcrypt
python init_data.py  # 初始化数据库

# 3. 安装前端依赖
cd ../frontend
npm install

# 4. 启动后端（端口 8000）
cd ../backend
python -m uvicorn main:app --port 8000 --reload

# 5. 启动前端（端口 5173）
cd ../frontend
npm run dev
```

访问 http://localhost:5173 开始游戏！

## 🎯 游戏流程

```
注册账号/游客登录 → 新手村(4个任务) → 解锁正式任务 → 运营操作 → 晋升职位
```

### 新手村任务
1. **第一课：发布公告** - 学习撰写产品公告
2. **第二课：数据分析** - 分析产品数据报表
3. **第三课：制定推广方案** - 制定预算分配方案
4. **第四课：跨部门协作** - 与开发团队沟通需求

### 职位晋升路线
```
运营专员 → 运营主管 → 运营经理 → 运营总监 → 运营副总裁
```

## 📁 项目结构

```
OperatingGame/
├── backend/                 # FastAPI 后端
│   ├── main.py            # 入口文件
│   ├── game.db            # SQLite 数据库
│   ├── init_data.py       # 数据初始化
│   └── app/
│       ├── database.py    # 数据库连接
│       ├── models.py      # 数据模型
│       ├── schemas.py     # 数据验证
│       ├── auth.py        # JWT 认证
│       └── routers/       # API 路由
│           ├── account.py
│           ├── character.py
│           ├── task.py
│           └── product.py
├── frontend/               # Vue3 前端
│   ├── public/images/     # 静态素材
│   └── src/
│       ├── views/         # 页面组件
│       ├── router/        # 路由配置
│       ├── stores/        # 状态管理
│       └── api/           # API 接口
└── img/                   # 原始素材
```

## 📖 策划文档

详细设计文档：[软件产品运营模拟经营游戏 V2.0](img/软件产品运营模拟经营游戏（优化版+架构完善+MVP+Roadmap）V2.0.md)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT License
