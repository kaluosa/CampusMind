from fastapi import APIRouter, Depends
from pydantic import BaseModel, constr

from app.user.service import UserService
from utils.auth import ensure_password_changed, get_current_user, require_admin
from app.user.models import User

router = APIRouter(prefix="/api/user", tags=["user"])


class LoginRequest(BaseModel):
    username: constr(min_length=1)
    password: constr(min_length=1)


class ChangePasswordRequest(BaseModel):
    old_password: constr(min_length=1)
    new_password: constr(min_length=6)


class ProfileUpdateRequest(BaseModel):
    full_name: constr(min_length=1)
    college: str | None = None
    class_name: str | None = None
    major: str | None = None


class CreateUserRequest(BaseModel):
    username: constr(min_length=1)
    full_name: constr(min_length=1)
    role: constr(regex="^(student|admin)$")
    college: str | None = None
    class_name: str | None = None
    major: str | None = None


class ResetPasswordRequest(BaseModel):
    username: constr(min_length=1)


@router.post("/login")
def login(body: LoginRequest):
    result = UserService.authenticate(body.username, body.password)
    return {
        "code": 0,
        "message": "登录成功",
        "data": {
            "token": result["token"],
            "must_reset_password": result["must_reset_password"],
            "role": result["user"].role,
            "full_name": result["user"].full_name,
        },
    }


@router.post("/change-password")
def change_password(body: ChangePasswordRequest, current_user: User = Depends(get_current_user)):
    UserService.change_password(current_user.username, body.old_password, body.new_password)
    return {"code": 0, "message": "密码修改成功", "data": None}


@router.get("/profile")
def profile(current_user: User = Depends(ensure_password_changed)):
    return {"code": 0, "message": "获取成功", "data": {
        "username": current_user.username,
        "full_name": current_user.full_name,
        "college": current_user.college,
        "class_name": current_user.class_name,
        "major": current_user.major,
        "role": current_user.role,
        "is_default_password": current_user.is_default_password,
    }}


@router.put("/profile")
def update_profile(body: ProfileUpdateRequest, current_user: User = Depends(ensure_password_changed)):
    user = UserService.update_profile(current_user.username, body.model_dump())
    return {"code": 0, "message": "更新成功", "data": {"username": user.username}}


@router.post("/admin/create")
def create_user(body: CreateUserRequest, _: User = Depends(require_admin)):
    user = UserService.create_user(body.model_dump())
    return {"code": 0, "message": "账号创建成功", "data": {"username": user.username}}


@router.post("/admin/reset-password")
def reset_password(body: ResetPasswordRequest, _: User = Depends(require_admin)):
    UserService.reset_password(body.username)
    return {"code": 0, "message": "密码已重置为123456", "data": None}


@router.get("/admin/list")
def list_users(offset: int = 0, limit: int = 20, _: User = Depends(require_admin)):
    users = UserService.list_users(offset, limit)
    return {"code": 0, "message": "查询成功", "data": [
        {
            "id": u.id,
            "username": u.username,
            "full_name": u.full_name,
            "role": u.role,
            "college": u.college,
            "class_name": u.class_name,
            "major": u.major,
            "is_default_password": u.is_default_password,
        }
        for u in users
    ]}
