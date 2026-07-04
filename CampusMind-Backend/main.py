from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.document.router import router as document_router
from app.knowledge_base.router import router as kb_router
from app.notice.router import router as notice_router
from app.statistics.router import router as statistics_router
from app.transaction.router import router as transaction_router
from app.user.router import router as user_router
from utils.exception import register_exception_handlers

app = FastAPI(title="CampusMind Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)
app.include_router(user_router)
app.include_router(kb_router)
app.include_router(transaction_router)
app.include_router(document_router)
app.include_router(notice_router)
app.include_router(statistics_router)


@app.get("/health")
def health_check() -> dict:
    return {"code": 0, "message": "ok", "data": {}}
