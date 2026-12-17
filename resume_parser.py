from docx import Document
from pypdf import PdfReader

MAX_SIZE = 5 * 1024 * 1024


def extract_text(file, name):
    if name.lower().endswith(".pdf"):
        return "\n".join(page.extract_text() or "" for page in PdfReader(file).pages)
    if name.lower().endswith(".docx"):
        doc = Document(file)
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        return "\n".join(parts)
    raise ValueError("Only PDF and DOCX files are supported")
