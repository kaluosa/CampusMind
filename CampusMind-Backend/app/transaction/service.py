from datetime import datetime
from typing import Any

from app.document.service import DocumentService
from app.transaction.approval_flow import ApprovalFlow
from app.transaction.models import Transaction
from database.db_session import SessionLocal
from utils.exception import BusinessException


class TransactionService:
    @staticmethod
    def submit_application(applicant: dict[str, Any], transaction_type: str, details: dict[str, Any]) -> Transaction:
        with SessionLocal() as db:
            transaction = Transaction(
                transaction_type=transaction_type,
                applicant_id=applicant.get("id"),
                applicant_username=applicant["username"],
                applicant_full_name=applicant.get("full_name", ""),
                applicant_college=applicant.get("college", ""),
                applicant_class=applicant.get("class_name", ""),
                applicant_major=applicant.get("major", ""),
                details=details,
                status="pending",
                created_at=datetime.utcnow(),
            )
            db.add(transaction)
            db.commit()
            db.refresh(transaction)
            DocumentService().generate_document(transaction)
            return transaction

    @staticmethod
    def get_user_applications(username: str, offset: int = 0, limit: int = 20) -> list[Transaction]: 
        with SessionLocal() as db:
            return db.query(Transaction).filter(Transaction.applicant_username == username).order_by(Transaction.id.desc()).offset(offset).limit(limit).all()

    @staticmethod
    def get_application(transaction_id: int) -> Transaction | None:
        with SessionLocal() as db:
            return db.query(Transaction).filter(Transaction.id == transaction_id).first()

    @staticmethod
    def list_applications(filters: dict[str, Any], offset: int = 0, limit: int = 20) -> list[Transaction]:
        with SessionLocal() as db:
            query = db.query(Transaction)
            if type := filters.get("transaction_type"):
                query = query.filter(Transaction.transaction_type == type)
            if status := filters.get("status"):
                query = query.filter(Transaction.status == status)
            if username := filters.get("applicant_username"):
                query = query.filter(Transaction.applicant_username == username)
            return query.order_by(Transaction.id.desc()).offset(offset).limit(limit).all()

    @staticmethod
    def approve_application(transaction_id: int, approver: str, status: str, opinion: str) -> Transaction:
        with SessionLocal() as db:
            transaction = db.query(Transaction).filter(Transaction.id == transaction_id).first()
            if not transaction:
                raise BusinessException(message="申请记录不存在", code=404)
            if not ApprovalFlow.can_transition(transaction.status, status):
                raise BusinessException(message="无法执行该审批操作", code=400)
            transaction.status = status
            transaction.approval_opinion = opinion
            transaction.approver = approver
            transaction.approval_time = datetime.utcnow()
            db.commit()
            db.refresh(transaction)
            return transaction

    @staticmethod
    def generate_document(transaction: Transaction) -> str:
        document_service = DocumentService()
        return document_service.generate_document(transaction)
