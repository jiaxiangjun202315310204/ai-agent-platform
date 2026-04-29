"""FastAPI 应用入口"""

from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """应用生命周期：启动时初始化资源，关闭时清理"""
    print(f"🚀 服务启动: http://{settings.HOST}:{settings.PORT}")
    yield
    print("👋 服务关闭")


app = FastAPI(
    title="AI Agent Platform",
    description="基于 LangGraph + FastAPI 的 AI 问答系统",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(router)
