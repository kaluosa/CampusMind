import os
from pathlib import Path
# 修正导入！！这是报错根源
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).parent.parent
STATIC_UPLOAD_WORD = BASE_DIR / "static" / "upload_word"
STATIC_GEN_DOCX = BASE_DIR / "static" / "gen_docx"
CHROMA_PERSIST_DIR = BASE_DIR / "chroma_db"
SQLITE_DB_PATH = BASE_DIR / "database" / "campusmind.db"

# 创建文件夹
for path in [STATIC_UPLOAD_WORD, STATIC_GEN_DOCX, CHROMA_PERSIST_DIR, BASE_DIR / "database"]:
    path.mkdir(exist_ok=True, parents=True)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    # 服务配置
    SERVICE_HOST: str = "127.0.0.1"
    SERVICE_PORT: int = 8000

    # 数据库
    SQLITE_URL: str = f"sqlite:///{SQLITE_DB_PATH}"
    DB_ECHO: bool = False

    # JWT
    JWT_SECRET_KEY: str = "campus-mind-secret-key-2026-random-xxxxxx"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440

    # LLM 大模型（DeepSeek兼容OpenAI接口）
    LLM_BASE_URL: str = "https://api.deepseek.com/v1"
    LLM_API_KEY: str = ""
    LLM_MODEL_NAME: str = "deepseek-chat"
    LLM_TEMPERATURE: float = 0.3

    # Chroma向量库
    CHROMA_PERSIST_PATH: Path = CHROMA_PERSIST_DIR
    CHROMA_COLLECTION_NAME: str = "campus_knowledge"

    # 文件存储
    UPLOAD_WORD_PATH: Path = STATIC_UPLOAD_WORD
    GEN_DOCX_PATH: Path = STATIC_GEN_DOCX

    # 业务常量
    ROLE_STUDENT: str = "student"
    ROLE_ADMIN: str = "admin"
    INIT_PASSWORD: str = "123456"

settings = Settings()