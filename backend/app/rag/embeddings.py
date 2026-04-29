"""Embedding 封装 — 把文本转成向量"""

from langchain_openai import OpenAIEmbeddings


def get_embeddings():
    """创建 Embedding 模型实例，使用 DeepSeek 的接口"""
    return OpenAIEmbeddings(
        model="text-embedding-ada-002",
        openai_api_base="https://api.deepseek.com",
        openai_api_key="your-api-key",  # 临时占位
    )
