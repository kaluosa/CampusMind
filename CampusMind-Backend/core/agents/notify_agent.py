from core.tools.notify_tool import NotifyTool


class NotifyAgent:
    def __init__(self) -> None:
        self.tool = NotifyTool()

    def send(self, user_id: int, title: str, content: str, notice_type: str = "approval") -> dict:
        return self.tool.create_notification(user_id, title, content, notice_type)
