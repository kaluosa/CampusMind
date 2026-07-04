from docx import Document


def parse_docx_text(file_path: str) -> str:
    document = Document(file_path)
    paragraphs = [p.text.strip() for p in document.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)
