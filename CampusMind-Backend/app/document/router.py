import os
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse

from app.document.service import DocumentService
from utils.auth import ensure_password_changed, require_admin, get_current_user
from app.user.models import User

router = APIRouter(prefix="/api/document", tags=["document"])


@router.get("/download/{filename}")
def download_document(filename: str, current_user: User = Depends(ensure_password_changed)):
    document_service = DocumentService()
    try:
        path = document_service.get_generated_file(filename)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="文件不存在")
    return FileResponse(path, filename=filename)
