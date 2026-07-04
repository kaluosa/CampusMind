from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, JSON
from database.db_session import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    transaction_type = Column(String(64), nullable=False)
    applicant_id = Column(Integer, nullable=True)
    applicant_username = Column(String(64), nullable=False)
    applicant_full_name = Column(String(128), nullable=False)
    applicant_college = Column(String(128), nullable=True)
    applicant_class = Column(String(128), nullable=True)
    applicant_major = Column(String(128), nullable=True)
    details = Column(JSON, nullable=False)
    status = Column(String(32), default="pending", nullable=False)
    approval_opinion = Column(String(512), nullable=True)
    approver = Column(String(128), nullable=True)
    approval_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
