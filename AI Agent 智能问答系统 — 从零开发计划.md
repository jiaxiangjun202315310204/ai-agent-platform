# AI Agent 智能问答系统 — 从零开发计划

## 技术栈

| 层 | 技术 | 说明 |
|----|------|------|
| 后端框架 | FastAPI + Uvicorn | Python 异步 Web 框架 |
| AI 框架 | LangChain + LangGraph | Agent 状态图编排 |
| 模型 | DeepSeek (ChatOpenAI 兼容) | 便宜，兼容 OpenAI SDK |
| 向量库 | ChromaDB | 本地向量数据库，免部署 |
| 记忆 | SQLite (LangGraph Checkpointer) | 对话历史持久化 |
| 安全 | LLM-based Prompt 检测 | 参考 safeguard.py |
| 前端 | Vue 3 + Vite + Pinia | 完整后台管理 |
| 部署 | Docker + docker-compose + Nginx | 前后端容器化 |

## 功能范围（标准版）

共 5 个 Agent + 安全审核：

1. **Research Agent** — 联网搜索 + 工具调用（计算器、天气）
2. **RAG Agent** — 知识库文档问答
3. **Supervisor Agent** — 多 Agent 协作调度
4. **Interrupt Agent** — 人工审核介入（Human-in-the-Loop）
5. **Chatbot** — 基础对话（兜底）
6. **Safeguard** — 内容安全审核（所有 Agent 共用）

前端页面：
- 登录页（简单认证）
- 聊天页（流式输出、Agent 切换、多对话管理）
- 知识库管理页（上传文档、查看分块、检索测试）
- 设置页（模型切换、API 配置）

## 开发流程（7 阶段）

### 阶段 1：项目骨架 + 配置（约 50 行）
- 创建目录结构
- `requirements.txt` 依赖
- `.env.example` 环境变量模板
- `core/config.py` 配置管理（pydantic-settings）
- `core/llm.py` 模型工厂（DeepSeek 优先）

### 阶段 2：数据模型 + RAG 模块（约 150 行）
- `schema/schema.py` 请求/响应 Pydantic 模型
- `rag/embeddings.py` Embedding 封装
- `rag/vector_store.py` ChromaDB 封装（增删查）
- `rag/ingestion.py` 文档导入（分块、向量化）

### 阶段 3：Agent 实现（约 400 行）
- `agents/tools.py` 工具定义（web_search, calculator, database_search）
- `agents/safeguard.py` Prompt 注入检测
- `agents/research_agent.py` 研究助手（决策循环）
- `agents/rag_agent.py` RAG 问答
- `agents/interrupt_agent.py` 人工审核
- `agents/supervisor_agent.py` 多 Agent 协作

### 阶段 4：API 服务层（约 200 行）
- `api/routes.py` 路由（/info, /invoke, /stream, /history, /health）
- 流式输出 SSE 实现
- `main.py` FastAPI 应用入口 + lifespan

### 阶段 5：Vue 3 前端（约 800 行）
- 项目初始化（Vite + Vue 3 + Pinia）
- `api/index.js` API 封装
- `stores/chat.js` 聊天状态管理
- `views/ChatView.vue` 聊天页面 + 流式渲染
- `views/KnowledgeView.vue` 知识库管理
- `views/SettingsView.vue` 设置页面
- `views/LoginView.vue` 登录页面
- `components/ChatMessage.vue` 消息气泡
- `components/AgentSelector.vue` Agent 选择器
- `App.vue` 整体布局（侧边栏 + 主内容区）

### 阶段 6：部署配置（约 50 行）
- `Dockerfile` (backend + frontend)
- `docker-compose.yml` 编排

### 阶段 7：测试验证
- 启动后端，Swagger 验证所有接口
- 启动前端，完整走通聊天流程
- 测试 RAG 导入 + 检索
- 测试流式输出

## 项目目录结构

```
D:\code\ai-learning\ai-platform\
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py
│   │   ├── agents/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── tools.py
│   │   │   ├── safeguard.py
│   │   │   ├── research_agent.py
│   │   │   ├── rag_agent.py
│   │   │   ├── interrupt_agent.py
│   │   │   └── supervisor_agent.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py
│   │   │   └── llm.py
│   │   ├── schema/
│   │   │   ├── __init__.py
│   │   │   └── schema.py
│   │   ├── memory/
│   │   │   ├── __init__.py
│   │   │   └── database.py
│   │   └── rag/
│   │       ├── __init__.py
│   │       ├── embeddings.py
│   │       ├── vector_store.py
│   │       └── ingestion.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   ├── api/index.js
│   │   ├── stores/chat.js
│   │   ├── views/
│   │   │   ├── LoginView.vue
│   │   │   ├── ChatView.vue
│   │   │   ├── KnowledgeView.vue
│   │   │   └── SettingsView.vue
│   │   └── components/
│   │       ├── ChatMessage.vue
│   │       └── AgentSelector.vue
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
├── docker-compose.yml
└── .env.example
```

## 学习路径（对应 7 阶段）

| 阶段 | 学习目标 | 面试对应问题 |
|------|---------|-------------|
| 1. 骨架+配置 | pydantic 配置管理、工厂模式 | "项目配置怎么管理的？" |
| 2. 数据+RAG | Pydantic 模型、向量数据库、Embedding | "RAG 流程是怎样的？chunk 怎么设？" |
| 3. Agent | LangGraph 状态图、决策循环、工具调用 | "Agent 决策循环怎么实现的？" |
| 3. Interrupt | Human-in-the-Loop 模式 | "人工审核怎么做的？" |
| 3. Supervisor | 多 Agent 协作架构 | "多 Agent 怎么协作的？" |
| 4. API 层 | FastAPI、SSE 流式输出 | "流式输出怎么实现的？" |
| 5. 前端 | Vue 3 + SSE 消费 | 展示项目时直接演示 |

## 验证方式

1. `curl http://localhost:8000/health` → 返回 `{"status":"ok"}`
2. `curl http://localhost:8000/info` → 返回 Agent 列表、模型列表
3. POST `/stream` 发送消息 → SSE 流式返回 token + 最终消息
4. RAG: 先导入文档 → 再提问 → 返回知识库相关内容
5. Supervisor: 提问需要搜索+计算的问题 → 多 Agent 协作完成
6. 前端 `http://localhost:5173` → 聊天界面可用，流式展示正常
