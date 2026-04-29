from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """单条聊天消息"""
    type: Literal["human", "ai", "tool"] = "human"
    content: str = ""
    run_id: str | None = None


class UserInput(BaseModel):
    """用户输入"""
    message: str
    agent_id: str = "research-assistant"
    model: str | None = None
    thread_id: str | None = None
    user_id: str | None = None


class StreamInput(UserInput):
    """流式输入，继承 UserInput"""
    stream_tokens: bool = True


class AgentInfo(BaseModel):
    """Agent 信息"""
    key: str
    description: str


class ServiceMetadata(BaseModel):
    """服务元信息"""
    agents: list[AgentInfo]
    models: list[str]
    default_agent: str
    default_model: str


class ChatHistoryInput(BaseModel):
    """对话历史请求"""
    thread_id: str


class ChatHistory(BaseModel):
    """对话历史响应"""
    messages: list[ChatMessage] = Field(default_factory=list)


class Feedback(BaseModel):
    """用户反馈"""
    run_id: str
    key: str = "user_score"
    score: float = 1.0


class FeedbackResponse(BaseModel):
    """反馈响应"""
    status: str = "ok"
