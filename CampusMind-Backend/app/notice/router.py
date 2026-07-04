from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.notice.service import NoticeService
from utils.auth import ensure_password_changed, require_admin
from app.user.models import User

router = APIRouter(prefix="/api/notice", tags=["notice"])


class PublishNoticeRequest(BaseModel):
    title: str
    content: str


@router.get("/mine")
def list_my_notices(offset: int = 0, limit: int = 20, current_user: User = Depends(ensure_password_changed)):
    notices = NoticeService.list_notices(current_user.id, None, offset, limit)
    return {"code": 0, "message": "查询成功", "data": [
        {
            "id": n.id,
            "title": n.title,
            "content": n.content,
            "notice_type": n.notice_type,
            "is_read": n.is_read,
            "created_at": n.created_at.isoformat(),
        }
        for n in notices
    ]}


@router.post("/read/{notice_id}")
def read_notice(notice_id: int, current_user: User = Depends(ensure_password_changed)):
    NoticeService.mark_read(notice_id, current_user.id)
    return {"code": 0, "message": "已标记为已读", "data": None}


@router.post("/publish")
def publish_notice(body: PublishNoticeRequest, current_user: User = Depends(require_admin)):
    notice = NoticeService.publish_notice(body.title, body.content)
    return {"code": 0, "message": "发布成功", "data": {"id": notice.id}}
