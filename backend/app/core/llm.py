from functools import cache

from langchain_openai import ChatOpenAI

from app.core.config import settings


@cache
def get_model(model_name: str | None = None):
    """创建 LLM 模型实例，默认使用 DeepSeek"""
    model = model_name or settings.DEFAULT_MODEL

    # DeepSeek 兼容 OpenAI SDK
    if "deepseek" in model.lower():
        return ChatOpenAI(
            model=model,
            temperature=0.5,
            streaming=True,
            openai_api_base="https://api.deepseek.com",
            openai_api_key=settings.DEEPSEEK_API_KEY.get_secret_value(),
        )

    # 标准 OpenAI
    return ChatOpenAI(
        model=model,
        temperature=0.5,
        streaming=True,
        openai_api_key=settings.OPENAI_API_KEY.get_secret_value(),
    )
