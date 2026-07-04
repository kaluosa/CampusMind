from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from database.db_session import Base


class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(256), nullable=False)
    title = Column(String(256), nullable=False)
    upload_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    source = Column(String(256), nullable=True)


class QARecord(Base):
    __tablename__ = "qa_records"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String(1024), nullable=False)
    answer = Column(String(2048), nullable=False)
    source = Column(String(256), nullable=False)
    username = Column(String(64), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
