"""ChromaDB 向量数据库封装 — 存储和检索文档"""

from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.core.config import settings
from app.rag.embeddings import get_embeddings


def get_vector_store() -> Chroma:
    """获取 ChromaDB 向量库实例（持久化）"""
    return Chroma(
        collection_name="knowledge_base",
        embedding_function=get_embeddings(),
        persist_directory=settings.CHROMA_PERSIST_DIR,
    )


def add_documents(docs: list[Document]):
    """添加文档到向量库"""
    store = get_vector_store()
    store.add_documents(docs)


def search_documents(query: str, k: int = 3) -> list[Document]:
    """检索最相关的文档片段"""
    store = get_vector_store()
    return store.similarity_search(query, k=k)


def delete_collection():
    """清空知识库"""
    store = get_vector_store()
    store.delete_collection()
