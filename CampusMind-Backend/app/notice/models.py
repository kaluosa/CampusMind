from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database.db_session import Base


class Notice(Base):
    __tablename__ = "notices"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    title = Column(String(256), nullable=False)
    content = Column(String(1024), nullable=False)
    notice_type = Column(String(64), nullable=False)
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
