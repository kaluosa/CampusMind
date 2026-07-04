import os
from docx import Document

from config.settings import settings


class DocxTool:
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

    def fill_template(self, transaction_type: str, form_data: dict, applicant: dict, filename: str) -> str:
        template_name = self.TEMPLATE_MAP.get(transaction_type)
        if not template_name:
            raise ValueError("Unsupported transaction type")
        template_path = os.path.join(settings.BASE_DIR, "app", "document", "template", template_name)
        document = Document(template_path)
        field_map = self.FIELD_MAP.get(transaction_type, {})
        for paragraph in document.paragraphs:
            for field_key, field_label in field_map.items():
                if field_label in paragraph.text:
                    text = paragraph.text.replace(field_label, str(form_data.get(field_key, "")))
                    paragraph.text = text
        output_path = os.path.join(settings.GEN_DOCX_PATH, filename)
        document.save(output_path)
        return output_path
