from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from config.security import decode_access_token
from app.user.models import User
from database.db_session import SessionLocal

security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)) -> User:
    token = credentials.credentials
    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Invalid authentication token")
    username = payload["sub"]
    with SessionLocal() as db:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return user


def ensure_password_changed(current_user: User = Depends(get_current_user)) -> User:
    if current_user.is_default_password:
        raise HTTPException(status_code=403, detail="首次登录必须修改密码")
    return current_user


def require_admin(current_user: User = Depends(ensure_password_changed)) -> User:
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return current_user
