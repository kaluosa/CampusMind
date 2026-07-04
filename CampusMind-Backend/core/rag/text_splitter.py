from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.settings import settings


def create_text_splitter() -> RecursiveCharacterTextSplitter:
    return RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP,
        separators=["\n", " ", ""]
    )
