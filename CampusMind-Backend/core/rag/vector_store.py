import os
from typing import Any

from chromadb import PersistentClient
from langchain.embeddings.openai import OpenAIEmbeddings

from config.settings import settings


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(
        openai_api_key=settings.DEEPSEEK_API_KEY,
        openai_api_base=settings.DEEPSEEK_BASE_URL,
        model=settings.DEEPSEEK_EMBEDDING_MODEL,
    )


def get_chroma_client() -> PersistentClient:
    os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
    return PersistentClient(path=settings.CHROMA_PERSIST_DIRECTORY)


def get_collection() -> Any:
    client = get_chroma_client()
    embeddings = get_embeddings()
    return client.get_collection(name=settings.CHROMA_COLLECTION_NAME, embedding_function=embeddings.embed_query)


def add_document_to_store(doc_id: str, texts: list[str], source: str) -> None:
    collection = get_collection()
    ids = [f"{doc_id}_{index}" for index in range(len(texts))]
    metadatas = [{"source": source, "doc_id": doc_id} for _ in texts]
    collection.add(ids=ids, documents=texts, metadatas=metadatas)


def delete_document_from_store(doc_id: str) -> None:
    collection = get_collection()
    collection.delete(where={"doc_id": doc_id})
