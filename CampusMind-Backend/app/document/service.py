import os
from docx import Document
from datetime import datetime

from app.transaction.models import Transaction
from config.settings import settings


class DocumentService:
    TEMPLATE_MAP = {
        "leave": "leave_application.docx",
        "scholarship": "scholarship_application.docx",
        "seat": "seat_application.docx",
    }

    FIELD_MAP = {
        "leave": {
            "student_id": "学号",
            "full_name": "姓名",
            "college": "学院",
            "class_name": "班级",
            "major": "专业",
            "leave_type": "请假类型",
            "start_date": "请假开始时间",
            "end_date": "请假结束时间",
            "leave_days": "请假天数",
            "reason": "请假事由",
            "apply_time": "申请时间",
            "status": "审批状态",
            "comment": "审批意见",
            "approver": "审批人",
            "approve_time": "审批时间",
        },
        "scholarship": {
            "student_id": "学号",
            "full_name": "姓名",
            "college": "学院",
            "class_name": "班级",
            "major": "专业",
            "award_level": "申请奖项等级",
            "academic_year": "申请学年",
            "gpa": "学业绩点",
            "awards": "主要获奖情况",
            "reason": "申请理由",
            "apply_time": "申请时间",
            "status": "审批状态",
            "comment": "审批意见",
            "approver": "审批人",
            "approve_time": "审批时间",
        },
        "seat": {
            "student_id": "学号",
            "full_name": "姓名",
            "college": "学院",
            "class_name": "班级",
            "major": "专业",
            "seat_date": "选座日期",
            "seat_period": "选座时段",
            "seat_area": "座位区域",
            "purpose": "使用事由",
            "apply_time": "申请时间",
            "status": "审批状态",
            "comment": "审批意见",
            "approver": "审批人",
            "approve_time": "审批时间",
        },
    }

    def generate_document(self, transaction: Transaction) -> str:
        template_name = self.TEMPLATE_MAP.get(transaction.transaction_type)
        if not template_name:
            raise ValueError("Unsupported transaction type")
        template_path = os.path.join(settings.BASE_DIR, "app", "document", "template", template_name)
        document = Document(template_path)
        field_map = self.FIELD_MAP.get(transaction.transaction_type, {})
        data = {
            "student_id": transaction.applicant_username,
            "full_name": transaction.applicant_full_name,
            "college": transaction.applicant_college,
            "class_name": transaction.applicant_class,
            "major": transaction.applicant_major,
            **transaction.details,
            "apply_time": transaction.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "status": transaction.status,
            "comment": transaction.approval_opinion or "",
            "approver": transaction.approver or "",
            "approve_time": transaction.approval_time.strftime("%Y-%m-%d %H:%M:%S") if transaction.approval_time else "",
        }
        for paragraph in document.paragraphs:
            for field_key, field_label in field_map.items():
                if field_label in paragraph.text:
                    paragraph.text = paragraph.text.replace(field_label, str(data.get(field_key, "")))
        os.makedirs(settings.GEN_DOCX_PATH, exist_ok=True)
        filename = f"{transaction.transaction_type}_{transaction.applicant_username}_{transaction.id}.docx"
        output_path = os.path.join(settings.GEN_DOCX_PATH, filename)
        document.save(output_path)
        return output_path

    def get_generated_file(self, filename: str) -> str:
        path = os.path.join(settings.GEN_DOCX_PATH, filename)
        if not os.path.exists(path):
            raise FileNotFoundError("文件不存在")
        return path
