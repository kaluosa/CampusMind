import os
import uuid
from datetime import datetime
from typing import Any

from fastapi import UploadFile

from app.knowledge_base.models import KnowledgeDocument, QARecord
from config.settings import settings
from core.rag.text_splitter import create_text_splitter
from core.rag.vector_store import add_document_to_store, delete_document_from_store
from core.rag.word_parser import parse_docx_text
from database.db_session import SessionLocal


class KnowledgeBaseService:
    @staticmethod
    def save_file(upload_file: UploadFile) -> str:
        os.makedirs(settings.UPLOAD_WORD_PATH, exist_ok=True)
        filename = f"{uuid.uuid4().hex}_{upload_file.filename}"
        target = os.path.join(settings.UPLOAD_WORD_PATH, filename)
        with open(target, "wb") as buffer:
            buffer.write(upload_file.file.read())
        return target

    @staticmethod
    def parse_and_index(file_path: str, title: str, source: str) -> None:
        text = parse_docx_text(file_path)
        splitter = create_text_splitter()
        chunks = splitter.split_text(text)
        doc_id = os.path.splitext(os.path.basename(file_path))[0]
        add_document_to_store(doc_id, chunks, source)

    @staticmethod
    def create_document_record(filename: str, title: str, source: str) -> KnowledgeDocument:
        with SessionLocal() as db:
            document = KnowledgeDocument(
                filename=filename,
                title=title,
                upload_time=datetime.utcnow(),
                source=source,
            )
            db.add(document)
            db.commit()
            db.refresh(document)
            return document

    @staticmethod
    def list_documents(offset: int = 0, limit: int = 20) -> list[KnowledgeDocument]:
        with SessionLocal() as db:
            return db.query(KnowledgeDocument).order_by(KnowledgeDocument.id.desc()).offset(offset).limit(limit).all()

    @staticmethod
    def delete_document(doc_id: int) -> None:
        with SessionLocal() as db:
            doc = db.query(KnowledgeDocument).filter(KnowledgeDocument.id == doc_id).first()
            if doc:
                delete_document_from_store(os.path.splitext(doc.filename)[0])
                db.delete(doc)
                db.commit()

    @staticmethod
    def get_document(doc_id: int) -> KnowledgeDocument | None:
        with SessionLocal() as db:
            return db.query(KnowledgeDocument).filter(KnowledgeDocument.id == doc_id).first()

    @staticmethod
    def create_qa_record(question: str, answer: str, source: str, username: str) -> QARecord:
        with SessionLocal() as db:
            record = QARecord(
                question=question,
                answer=answer,
                source=source,
                username=username,
                created_at=datetime.utcnow(),
            )
            db.add(record)
            db.commit()
            db.refresh(record)
            return record

    @staticmethod
    def list_qa_records(username: str, offset: int = 0, limit: int = 20) -> list[QARecord]:
        with SessionLocal() as db:
            return db.query(QARecord).filter(QARecord.username == username).order_by(QARecord.id.desc()).offset(offset).limit(limit).all()
