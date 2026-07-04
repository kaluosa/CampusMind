from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from pydantic import BaseModel

from app.knowledge_base.service import KnowledgeBaseService
from core.rag.retrieval import RAGService
from utils.auth import ensure_password_changed, require_admin
from app.user.models import User

router = APIRouter(prefix="/api/kb", tags=["knowledge_base"])


class QARequest(BaseModel):
    question: str


class QAHistoryRequest(BaseModel):
    offset: int = 0
    limit: int = 20


class QARequest(BaseModel):
    question: str


@router.post("/upload")
def upload_document(
    title: str,
    source: str,
    file: UploadFile = File(...),
    current_user: User = Depends(require_admin),
):
    if file.content_type != "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        raise HTTPException(status_code=400, detail="仅支持 .docx 文件格式")
    file_path = KnowledgeBaseService.save_file(file)
    KnowledgeBaseService.parse_and_index(file_path, title, source)
    KnowledgeBaseService.create_document_record(file.filename, title, source)
    return {"code": 0, "message": "上传成功", "data": None}


@router.get("/list")
def list_documents(offset: int = 0, limit: int = 20, current_user: User = Depends(require_admin)):
    docs = KnowledgeBaseService.list_documents(offset, limit)
    return {
        "code": 0,
        "message": "查询成功",
        "data": [
            {"id": d.id, "filename": d.filename, "title": d.title, "source": d.source, "upload_time": d.upload_time.isoformat()}
            for d in docs
        ],
    }


@router.delete("/delete/{doc_id}")
def delete_document(doc_id: int, current_user: User = Depends(require_admin)):
    KnowledgeBaseService.delete_document(doc_id)
    return {"code": 0, "message": "删除成功", "data": None}


@router.post("/qa")
def ask_question(body: QARequest, current_user: User = Depends(ensure_password_changed)):
    rag_service = RAGService()
    result = rag_service.get_answer(body.question)
    KnowledgeBaseService.create_qa_record(body.question, result["answer"], result["source"], current_user.username)
    return {"code": 0, "message": "回答成功", "data": result}


@router.post("/qa/history")
def qa_history(body: QAHistoryRequest, current_user: User = Depends(ensure_password_changed)):
    records = KnowledgeBaseService.list_qa_records(current_user.username, body.offset, body.limit)
    return {
        "code": 0,
        "message": "查询成功",
        "data": [
            {
                "id": record.id,
                "question": record.question,
                "answer": record.answer,
                "source": record.source,
                "created_at": record.created_at.isoformat(),
            }
            for record in records
        ],
    }
