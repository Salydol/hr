from io import BytesIO
from pathlib import Path
from typing import Optional

from docx import Document

from src.utils.text_cleaner import clean_text


def extract_docx_text(file_bytes: Optional[bytes] = None, file_path: Optional[str] = None) -> str:
    if not file_bytes and not file_path:
        return ""
    try:
        if file_bytes:
            document = Document(BytesIO(file_bytes))
        else:
            document = Document(Path(file_path))
        text_parts = [p.text for p in document.paragraphs if p.text and p.text.strip()]
        for table in document.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text and cell.text.strip())
                if row_text:
                    text_parts.append(row_text)
        text = "\n".join(text_parts)
        return clean_text(text)
    except Exception:
        return ""
