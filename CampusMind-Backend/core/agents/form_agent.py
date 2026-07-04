from core.agents.base_agent import BaseAgent


class FormAgent(BaseAgent):
    REQUIRED_FIELDS = {
        "leave": ["leave_type", "start_date", "end_date", "leave_days", "reason"],
        "scholarship": ["award_level", "academic_year", "gpa", "awards", "reason"],
        "seat": ["seat_date", "seat_period", "seat_area", "purpose"],
    }

    def validate(self, transaction_type: str, data: dict) -> dict:
        missing = [field for field in self.REQUIRED_FIELDS.get(transaction_type, []) if field not in data or data[field] in (None, "")]
        if missing:
            return {
                "complete": False,
                "missing_fields": missing,
                "question": "请补充以下信息：" + ", ".join(missing),
            }
        return {"complete": True, "missing_fields": [], "question": "表单信息已完整。"}
