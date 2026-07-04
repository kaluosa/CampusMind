from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database.db_session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(64), unique=True, nullable=False, index=True)
    full_name = Column(String(128), nullable=False)
    college = Column(String(128), nullable=True)
    class_name = Column(String(128), nullable=True)
    major = Column(String(128), nullable=True)
    role = Column(String(32), nullable=False, default="student")
    password_hash = Column(String(256), nullable=False)
    is_default_password = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
