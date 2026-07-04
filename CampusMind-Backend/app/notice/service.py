from datetime import datetime
from typing import List

from sqlalchemy import or_

from app.notice.models import Notice
from database.db_session import SessionLocal


class NoticeService:
    @staticmethod
    def send(user_id: int, title: str, content: str, notice_type: str = "approval") -> Notice:
        with SessionLocal() as db:
            notice = Notice(
                user_id=user_id,
                title=title,
                content=content,
                notice_type=notice_type,
                is_read=False,
                created_at=datetime.utcnow(),
            )
            db.add(notice)
            db.commit()
            db.refresh(notice)
            return notice

    @staticmethod
    def list_notices(user_id: int, notice_type: str | None = None, offset: int = 0, limit: int = 20) -> List[Notice]:
        with SessionLocal() as db:
            query = db.query(Notice).filter(
                or_(Notice.user_id == user_id, Notice.user_id == 0, Notice.notice_type == "announcement")
            )
            if notice_type:
                query = query.filter(Notice.notice_type == notice_type)
            return query.order_by(Notice.id.desc()).offset(offset).limit(limit).all()

    @staticmethod
    def mark_read(notice_id: int, user_id: int) -> None:
        with SessionLocal() as db:
            notice = db.query(Notice).filter(Notice.id == notice_id, Notice.user_id == user_id).first()
            if notice:
                notice.is_read = True
                db.commit()

    @staticmethod
    def publish_notice(title: str, content: str) -> Notice:
        with SessionLocal() as db:
            notice = Notice(
                user_id=0,
                title=title,
                content=content,
                notice_type="announcement",
                is_read=False,
                created_at=datetime.utcnow(),
            )
            db.add(notice)
            db.commit()
            db.refresh(notice)
            return notice
