from typing import Any

from config.settings import settings
from core.agents.rag_agent import RAGAgent
from core.rag.vector_store import get_collection


def retrieve_similar(question: str) -> dict[str, Any]:
    if settings.MOCK_MODE:
        return {
            "answer": "这是来自知识库的模拟回复，若无关请咨询教务处。",
            "source": "模拟文档.docx",
            "context": "模拟文档内容片段",
        }
    collection = get_collection()
    results = collection.query(query_texts=[question], n_results=3)
    docs = []
    if results and results.get("documents"):
        for doc_texts, metadatas in zip(results["documents"], results["metadatas"]):
            for text, meta in zip(doc_texts, metadatas):
                docs.append({"text": text, "source": meta.get("source", "unknown")})
    if not docs:
        return {"answer": "知识库中暂无相关信息，请咨询教务处", "source": "", "context": ""}
    top = docs[0]
    return {"answer": top["text"], "source": top["source"], "context": top["text"]}


class RAGService:
    def __init__(self) -> None:
        self.agent = RAGAgent()

    def get_answer(self, question: str) -> dict[str, Any]:
        retrieved = retrieve_similar(question)
        if settings.MOCK_MODE or retrieved["source"]:
            answer = retrieved["answer"]
            if settings.MOCK_MODE:
                answer = "这是来自知识库的模拟回复，若无关请咨询教务处。"
            return {"answer": f"{answer} 来源：{retrieved['source']}", "source": retrieved["source"]}

        context = retrieved["context"]
        prompt = f"根据以下内容回答问题，禁止编造。\n内容：{context}\n问题：{question}\n请在回答末尾附上来源文档名称。"
        raw = self.agent.answer(context, question)
        return {"answer": raw, "source": retrieved.get("source", "")}
