import os
from datetime import datetime

from core.tools.docx_tool import DocxTool


class DocGenAgent:
    def __init__(self) -> None:
        self.tool = DocxTool()

    def generate(self, transaction_type: str, form_data: dict, applicant: dict) -> str:
        now = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        filename = f"{transaction_type}_{applicant.get('username')}_{now}.docx"
        return self.tool.fill_template(transaction_type, form_data, applicant, filename)
