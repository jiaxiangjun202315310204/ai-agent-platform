from enum import StrEnum

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class ModelProvider(StrEnum):
    DEEPSEEK = "deepseek"
    OPENAI = "openai"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
    )

    # 服务配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # LLM API 配置
    DEEPSEEK_API_KEY: SecretStr | None = None
    OPENAI_API_KEY: SecretStr | None = None

    # 默认模型
    DEFAULT_MODEL: str = "deepseek-chat"
    DEFAULT_PROVIDER: ModelProvider = ModelProvider.DEEPSEEK

    # 数据库
    DATABASE_PATH: str = "./data/checkpoints.db"

    # 知识库
    CHROMA_PERSIST_DIR: str = "./data/chroma"

    # 可选工具
    OPENWEATHERMAP_API_KEY: str | None = None


settings = Settings()
