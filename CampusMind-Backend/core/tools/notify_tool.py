from datetime import datetime

from database.db_session import SessionLocal
from app.notice.models import Notice


class NotifyTool:
    def create_notification(self, user_id: int, title: str, content: str, notice_type: str = "approval") -> dict:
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
            return {
                "id": notice.id,
                "user_id": notice.user_id,
                "title": notice.title,
                "content": notice.content,
                "notice_type": notice.notice_type,
                "is_read": notice.is_read,
                "created_at": notice.created_at.isoformat(),
            }
