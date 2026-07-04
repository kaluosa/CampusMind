from datetime import datetime
from typing import Any

from app.user.models import User
from config.security import verify_password, hash_password, create_access_token
from database.db_session import SessionLocal
from utils.exception import BusinessException


class UserService:
    @staticmethod
    def authenticate(username: str, password: str) -> dict[str, Any]:
        with SessionLocal() as db:
            user = db.query(User).filter(User.username == username).first()
            if not user or not verify_password(password, user.password_hash):
                raise BusinessException(message="用户名或密码错误", code=401)
            if user.is_default_password:
                token = create_access_token({"sub": user.username, "role": user.role})
                return {"user": user, "token": token, "must_reset_password": True}
            token = create_access_token({"sub": user.username, "role": user.role})
            return {"user": user, "token": token, "must_reset_password": False}

    @staticmethod
    def change_password(username: str, old_password: str, new_password: str) -> None:
        with SessionLocal() as db:
            user = db.query(User).filter(User.username == username).first()
            if not user or not verify_password(old_password, user.password_hash):
                raise BusinessException(message="旧密码错误", code=400)
            user.password_hash = hash_password(new_password)
            user.is_default_password = False
            db.commit()

    @staticmethod
    def get_profile(username: str) -> User | None:
        with SessionLocal() as db:
            return db.query(User).filter(User.username == username).first()

    @staticmethod
    def update_profile(username: str, data: dict[str, Any]) -> User:
        with SessionLocal() as db:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                raise BusinessException(message="用户不存在", code=404)
            for key in ["full_name", "college", "class_name", "major"]:
                if key in data:
                    setattr(user, key, data[key])
            db.commit()
            db.refresh(user)
            return user

    @staticmethod
    def create_user(data: dict[str, Any]) -> User:
        with SessionLocal() as db:
            if db.query(User).filter(User.username == data["username"]).first():
                raise BusinessException(message="账号已存在", code=400)
            user = User(
                username=data["username"],
                full_name=data["full_name"],
                college=data.get("college", ""),
                class_name=data.get("class_name", ""),
                major=data.get("major", ""),
                role=data.get("role", "student"),
                password_hash=hash_password(data.get("password", "123456")),
                is_default_password=True,
                created_at=datetime.utcnow(),
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            return user

    @staticmethod
    def reset_password(username: str) -> None:
        with SessionLocal() as db:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                raise BusinessException(message="用户不存在", code=404)
            user.password_hash = hash_password("123456")
            user.is_default_password = True
            db.commit()

    @staticmethod
    def list_users(offset: int = 0, limit: int = 20) -> list[User]:
        with SessionLocal() as db:
            return db.query(User).order_by(User.id.asc()).offset(offset).limit(limit).all()
