"""API 路由 — 基础骨架"""

from fastapi import APIRouter

from app.core.config import settings
from app.schema.schema import AgentInfo, ServiceMetadata

router = APIRouter()


@router.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "ok"}


@router.get("/info")
async def info():
    """获取服务元信息"""
    return ServiceMetadata(
        agents=[
            AgentInfo(key="chatbot", description="基础对话助手"),
        ],
        models=["deepseek-chat"],
        default_agent="chatbot",
        default_model=settings.DEFAULT_MODEL,
    )
