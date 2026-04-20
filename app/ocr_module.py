from __future__ import annotations
from pathlib import Path
from PIL import Image
import pytesseract

from .utils import clean_text

def extract_text_from_file(path: str | Path) -> str:
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix == ".txt":
        return clean_text(path.read_text(encoding="utf-8"))

    if suffix in {".png", ".jpg", ".jpeg"}:
        try:
            image = Image.open(path)
            text = pytesseract.image_to_string(image, lang="eng+rus")
            return clean_text(text)
        except Exception:
            return ""

    return ""

def extract_text_from_bytes(file_name: str, payload: bytes) -> str:
    suffix = Path(file_name).suffix.lower()

    if suffix == ".txt":
        return clean_text(payload.decode("utf-8", errors="ignore"))

    if suffix in {".png", ".jpg", ".jpeg"}:
        try:
            from io import BytesIO
            image = Image.open(BytesIO(payload))
            text = pytesseract.image_to_string(image, lang="eng+rus")
            return clean_text(text)
        except Exception:
            return ""

    return ""