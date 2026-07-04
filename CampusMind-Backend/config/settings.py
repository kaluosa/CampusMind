from pathlib import Path
# 修复1：正确导入BaseSettings和配置工具
from pydantic_settings import BaseSettings, SettingsConfigDict

# 当前文件：config/settings.py
# __file__ = config/settings.py
# .parent = config文件夹
# .parent.parent = 项目根目录 CampusMind-Backend
BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    MOCK_MODE: bool = True

    DEEPSEEK_API_KEY: str = "your_deepseek_api_key_here"
    DEEPSEEK_BASE_URL: str = "https://api.deepseek.com/v1"
    DEEPSEEK_CHAT_MODEL: str = "deepseek-chat"
    DEEPSEEK_EMBEDDING_MODEL: str = "deepseek-embedding"

    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    # 修复2：删除多余../，BASE_DIR已经是项目根目录
    CHROMA_PERSIST_DIRECTORY: str = str(BASE_DIR / "static" / "chroma_db")
    CHROMA_COLLECTION_NAME: str = "campus_knowledge"

    SQLITE_DB_PATH: str = str(BASE_DIR / "database" / "campusmind.db")

    UPLOAD_WORD_PATH: str = str(BASE_DIR / "static" / "upload_word")
    GEN_DOCX_PATH: str = str(BASE_DIR / "static" / "gen_docx")

    JWT_SECRET_KEY: str = "campusmind_secret_key_2024"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440

    # 修复3：v2标准配置写法，替代旧的class Config
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8"
    )

settings = Settings()