# AI Agent Platform

基于 LangGraph + FastAPI + Vue 3 的 AI 智能问答系统。

## 功能特性

- **Research Agent** — 联网搜索 + 工具调用（计算器、天气查询）
- **RAG Agent** — 基于知识库的文档问答
- **Supervisor Agent** — 多 Agent 协作调度
- **Interrupt Agent** — 人工审核介入（Human-in-the-Loop）
- **流式输出** — 支持 SSE 逐 token 打字机效果
- **多模型切换** — 默认 DeepSeek，可切换 OpenAI 等

## 快速开始

### 后端

```bash
cd backend
cp .env.example .env  # 填入 DEEPSEEK_API_KEY
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

## 项目结构

```
backend/
├── app/
│   ├── api/        # HTTP 路由
│   ├── agents/     # Agent 定义
│   ├── core/       # 配置、模型工厂
│   ├── schema/     # 数据模型
│   └── rag/        # 知识库模块
└── requirements.txt

frontend/
├── src/
│   ├── views/      # 页面
│   └── components/ # 组件
└── package.json
```

## 技术栈

- **后端**: FastAPI, LangChain, LangGraph, ChromaDB
- **前端**: Vue 3, Vite, Pinia
- **模型**: DeepSeek (OpenAI 兼容)
- **部署**: Docker, docker-compose
