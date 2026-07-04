from core.agents.base_agent import BaseAgent
from config.settings import settings


class IntentAgent(BaseAgent):
    def recognize(self, text: str) -> dict:
        if settings.MOCK_MODE:
            lower_text = text.lower()
            if "请假" in lower_text:
                return {
                    "transaction_type": "leave",
                    "extracted_info": {},
                    "need_confirm": False,
                    "question": "请提供请假类型、开始时间、结束时间和事由。",
                }
            if "奖学金" in lower_text:
                return {
                    "transaction_type": "scholarship",
                    "extracted_info": {},
                    "need_confirm": False,
                    "question": "请提供申请等级、学年、绩点、获奖情况和理由。",
                }
            if "图书馆" in lower_text or "选座" in lower_text:
                return {
                    "transaction_type": "seat",
                    "extracted_info": {},
                    "need_confirm": False,
                    "question": "请提供选座日期、时段、区域和使用事由。",
                }
            return {
                "transaction_type": "unknown",
                "extracted_info": {},
                "need_confirm": False,
                "question": "请描述您的事务需求。",
            }
        prompt = f"识别以下文本事务类型，请输出JSON格式：transaction_type, extracted_info, need_confirm, question。文本：{text}"
        result = self.call_model([{"content": prompt}])
        return {"raw": result}
