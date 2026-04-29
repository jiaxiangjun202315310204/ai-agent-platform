"""文档导入 — 分块 + 向量化 + 存储"""

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.rag.vector_store import add_documents


def load_text_file(file_path: str):
    """加载文本文件并导入知识库"""
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    # 分块：每块 500 字符，重叠 50
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", "。", "!", "?", "；", "，", " ", ""],
    )
    chunks = splitter.split_documents(documents)

    add_documents(chunks)
    return len(chunks)
