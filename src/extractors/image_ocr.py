from io import BytesIO
import os
from pathlib import Path
from typing import Optional

import pytesseract
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

from src.utils.text_cleaner import clean_text


def _preprocess_for_ocr(image: Image.Image) -> Image.Image:
    gray = ImageOps.grayscale(image)
    contrasted = ImageEnhance.Contrast(gray).enhance(2.0)
    sharpened = contrasted.filter(ImageFilter.SHARPEN)
    return sharpened.point(lambda p: 255 if p > 150 else 0)


def _configure_tesseract() -> None:
    if os.name != "nt":
        return
    default_path = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
    if default_path.exists():
        pytesseract.pytesseract.tesseract_cmd = str(default_path)


def get_ocr_diagnostics() -> str:
    try:
        _configure_tesseract()
        version = pytesseract.get_tesseract_version()
        return f"Tesseract доступен: версия {version}"
    except Exception:
        return (
            "Tesseract OCR недоступен. Установите Tesseract и языковые пакеты rus/eng, "
            "затем проверьте, что `tesseract.exe` доступен в PATH."
        )


def _build_image_variants(image: Image.Image) -> list[Image.Image]:
    base = image.convert("RGB")
    gray = ImageOps.grayscale(base)
    upscaled = gray.resize((gray.width * 2, gray.height * 2))
    contrasted = ImageEnhance.Contrast(gray).enhance(1.8)
    sharpened = contrasted.filter(ImageFilter.SHARPEN)
    thresholded = _preprocess_for_ocr(base)
    return [base, gray, upscaled, contrasted, sharpened, thresholded]


def extract_text_from_image(file_bytes: Optional[bytes] = None, file_path: Optional[str] = None, lang: str = "rus+eng") -> str:
    if not file_bytes and not file_path:
        return ""
    try:
        _configure_tesseract()
        image = Image.open(BytesIO(file_bytes)) if file_bytes else Image.open(Path(file_path))
        variants = _build_image_variants(image)
        configs = ["--oem 3 --psm 3", "--oem 3 --psm 6", "--oem 3 --psm 4", "--oem 3 --psm 11"]
        languages = [lang, "rus", "eng"]
        best = ""
        for current_lang in languages:
            for cfg in configs:
                for variant in variants:
                    try:
                        candidate = clean_text(pytesseract.image_to_string(variant, lang=current_lang, config=cfg))
                        if len(candidate) > len(best):
                            best = candidate
                    except Exception:
                        continue
        return best
    except Exception:
        return ""
