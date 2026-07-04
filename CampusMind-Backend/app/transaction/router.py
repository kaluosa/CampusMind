from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import or_
from typing import Any

from app.transaction.service import TransactionService
from utils.auth import ensure_password_changed, require_admin
from app.user.models import User
from app.notice.service import NoticeService

router = APIRouter(prefix="/api/transaction", tags=["transaction"])


class SubmitApplicationRequest(BaseModel):
    transaction_type: str = Field(..., regex="^(leave|scholarship|seat)$")
    details: dict[str, Any]


class ApproveRequest(BaseModel):
    status: str = Field(..., regex="^(approved|rejected)$")
    opinion: str


@router.post("/submit")
def submit_application(body: SubmitApplicationRequest, current_user: User = Depends(ensure_password_changed)):
    transaction = TransactionService.submit_application(
        {
            "username": current_user.username,
            "full_name": current_user.full_name,
            "college": current_user.college,
            "class_name": current_user.class_name,
            "major": current_user.major,
        },
        body.transaction_type,
        body.details,
    )
    return {"code": 0, "message": "提交成功", "data": {"transaction_id": transaction.id}}


@router.get("/mine")
def list_my_applications(offset: int = 0, limit: int = 20, current_user: User = Depends(ensure_password_changed)):
    items = TransactionService.get_user_applications(current_user.username, offset, limit)
    return {"code": 0, "message": "查询成功", "data": [
        {
            "id": item.id,
            "transaction_type": item.transaction_type,
            "details": item.details,
            "status": item.status,
            "approval_opinion": item.approval_opinion,
            "approver": item.approver,
            "approval_time": item.approval_time.isoformat() if item.approval_time else None,
            "created_at": item.created_at.isoformat(),
        }
        for item in items
    ]}


@router.get("/{transaction_id}")
def get_application(transaction_id: int, current_user: User = Depends(ensure_password_changed)):
    item = TransactionService.get_application(transaction_id)
    if not item or item.applicant_username != current_user.username and current_user.role != "admin":
        raise HTTPException(status_code=404, detail="申请记录不存在")
    return {"code": 0, "message": "查询成功", "data": {
        "id": item.id,
        "transaction_type": item.transaction_type,
        "details": item.details,
        "status": item.status,
        "approval_opinion": item.approval_opinion,
        "approver": item.approver,
        "approval_time": item.approval_time.isoformat() if item.approval_time else None,
        "created_at": item.created_at.isoformat(),
    }}


@router.get("/list")
def list_applications(
    transaction_type: str | None = None,
    status: str | None = None,
    applicant_username: str | None = None,
    offset: int = 0,
    limit: int = 20,
    current_user: User = Depends(require_admin),
):
    items = TransactionService.list_applications(
        {"transaction_type": transaction_type, "status": status, "applicant_username": applicant_username},
        offset,
        limit,
    )
    return {"code": 0, "message": "查询成功", "data": [
        {
            "id": item.id,
            "transaction_type": item.transaction_type,
            "applicant_username": item.applicant_username,
            "applicant_full_name": item.applicant_full_name,
            "status": item.status,
            "created_at": item.created_at.isoformat(),
        }
        for item in items
    ]}


@router.post("/approve/{transaction_id}")
def approve_application(
    transaction_id: int,
    body: ApproveRequest,
    current_user: User = Depends(require_admin),
):
    transaction = TransactionService.approve_application(transaction_id, current_user.username, body.status, body.opinion)
    NoticeService.send(
        user_id=transaction.applicant_id or 0,
        title=f"审批结果：{transaction.transaction_type}",
        content=f"您的申请已{body.status}，审批意见：{body.opinion}",
        notice_type="approval",
    )
    return {"code": 0, "message": "审批成功", "data": {"transaction_id": transaction.id}}
