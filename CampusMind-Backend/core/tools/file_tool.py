import os
from pathlib import Path

from config.settings import settings


def ensure_directory(path: str) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)


class FileTool:
    def __init__(self) -> None:
        ensure_directory(settings.UPLOAD_WORD_PATH)
        ensure_directory(settings.GEN_DOCX_PATH)

    def save_upload(self, filename: str, content: bytes) -> str:
        ensure_directory(settings.UPLOAD_WORD_PATH)
        target = os.path.join(settings.UPLOAD_WORD_PATH, filename)
        with open(target, "wb") as f:
            f.write(content)
        return target

    def save_generated(self, filename: str, content: bytes) -> str:
        ensure_directory(settings.GEN_DOCX_PATH)
        target = os.path.join(settings.GEN_DOCX_PATH, filename)
        with open(target, "wb") as f:
            f.write(content)
        return target
