from io import BytesIO
from typing import Optional

import fitz
import pytesseract
from pdf2image import convert_from_bytes, convert_from_path

from src.utils.text_cleaner import clean_text


def _ocr_pdf(file_bytes: Optional[bytes] = None, file_path: Optional[str] = None, lang: str = "rus+eng") -> str:
    try:
        pages = convert_from_bytes(file_bytes) if file_bytes else convert_from_path(file_path)
        text_parts = [pytesseract.image_to_string(page, lang=lang) for page in pages]
        return clean_text("\n".join(text_parts))
    except Exception:
        return ""


def extract_pdf_text(file_bytes: Optional[bytes] = None, file_path: Optional[str] = None) -> str:
    if not file_bytes and not file_path:
        return ""
    try:
        pdf_stream = BytesIO(file_bytes) if file_bytes else file_path
        doc = fitz.open(stream=pdf_stream, filetype="pdf") if file_bytes else fitz.open(file_path)
        text = "\n".join(page.get_text("text") for page in doc)
        doc.close()
        cleaned = clean_text(text)
        if cleaned:
            return cleaned
        return _ocr_pdf(file_bytes=file_bytes, file_path=file_path)
    except Exception:
        return _ocr_pdf(file_bytes=file_bytes, file_path=file_path)
