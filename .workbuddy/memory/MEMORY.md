# OperatingGame 项目长期记忆

## GitHub 仓库
- 仓库地址：https://github.com/lifengss/OperatingGame
- 用户名：lifengss

## 项目信息
- 名称：软件产品运营模拟经营游戏（MVP版本）
- 路径：d:/self_coding/OperatingGame
- 技术栈：Electron + Vue3 + TypeScript（前端） | Python FastAPI + SQLite（后端）

## 项目结构
- frontend/：Vite + Vue3 前端，端口 5173
- backend/：FastAPI 后端，端口 8000，数据库 backend/game_data.db

## 启动方式
- 后端：`cd backend && python -m uvicorn main:app --port 8000 --reload`
- 前端：需要设置 Node PATH，命令：
  `$env:PATH = "C:\Users\lif_lc\.workbuddy\binaries\node\versions\20.18.0.installing.23856.__extract_temp__\node-v20.18.0-win-x64;$env:PATH"; cd frontend; npx vite`

## 核心设计决策
- MVP 阶段使用 SQLite（本地），不需要 MySQL
- 反馈系统使用模拟模式（is_simulated=True），不对接真实渠道
- 任务评分基于：文案长度 + 预算分配 + 决策力属性
- 新手村4个任务完成后 tutorial_completed=True，解锁正式任务

## 游戏核心数据
- 4款产品：KOS(id=1)/ClawManager(id=2)/AIStation(id=3)/EPAI(id=4)
- 7个任务模板已预置（新手村4个 + KOS日常/进阶 + ClawManager推广）
- 职位顺序：specialist → supervisor → manager → director → vp
- 晋升条件：职位经验达标 + 2款产品指标≥60%
