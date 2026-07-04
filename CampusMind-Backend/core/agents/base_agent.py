from __future__ import annotations

from typing import Any

from langchain.chat_models import ChatOpenAI
from langchain.schema import AIMessage, HumanMessage, SystemMessage

from config.settings import settings


class BaseAgent:
    def __init__(self) -> None:
        self.llm = self.get_llm()

    def get_llm(self) -> ChatOpenAI:
        return ChatOpenAI(
            model_name=settings.DEEPSEEK_CHAT_MODEL,
            openai_api_key=settings.DEEPSEEK_API_KEY,
            openai_api_base=settings.DEEPSEEK_BASE_URL,
            temperature=0.2,
            max_retries=2,
        )

    def mock_llm(self, prompt: str) -> str:
        if "请假" in prompt:
            return "{\"transaction_type\": \"leave\", \"extracted_info\": {\"leave_type\": \"事假\"}, \"need_confirm\": false, \"question\": \"请提供请假开始与结束时间。\"}"
        return "{\"message\": \"模拟大模型响应\"}"

    def call_model(self, messages: list[Any]) -> str:
        if settings.MOCK_MODE:
            prompt = " ".join([m.content for m in messages if hasattr(m, "content")])
            return self.mock_llm(prompt)
        try:
            response = self.llm(messages)
            return response.content
        except Exception as exc:
            return f"模型调用失败：{exc}"
