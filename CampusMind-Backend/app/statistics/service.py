from collections import Counter
from datetime import datetime

from app.transaction.models import Transaction
from database.db_session import SessionLocal


class StatisticsService:
    @staticmethod
    def summary() -> dict:
        with SessionLocal() as db:
            total = db.query(Transaction).count()
            approved = db.query(Transaction).filter(Transaction.status == "approved").count()
            rejected = db.query(Transaction).filter(Transaction.status == "rejected").count()
            pending = db.query(Transaction).filter(Transaction.status == "pending").count()
            return {
                "total": total,
                "approved": approved,
                "rejected": rejected,
                "pending": pending,
                "approval_rate": (approved / total * 100) if total else 0,
            }

    @staticmethod
    def type_ratio() -> dict:
        with SessionLocal() as db:
            records = db.query(Transaction.transaction_type).all()
            counter = Counter([row[0] for row in records])
            return {"leave": counter.get("leave", 0), "scholarship": counter.get("scholarship", 0), "seat": counter.get("seat", 0)}

    @staticmethod
    def monthly_trend(months: int = 6) -> dict:
        with SessionLocal() as db:
            now = datetime.utcnow()
            items = db.query(Transaction.created_at).all()
            counter = Counter()
            for row in items:
                created = row[0]
                month = created.strftime("%Y-%m")
                counter[month] += 1
            labels = sorted(counter.keys())[-months:]
            return {"labels": labels, "values": [counter.get(label, 0) for label in labels]}
