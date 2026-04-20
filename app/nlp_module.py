from __future__ import annotations
import re
from typing import Any

from .utils import clean_text, safe_float

DATE_RE = re.compile(r"\b(\d{2}[./-]\d{2}[./-]\d{4}|\d{4}-\d{2}-\d{2})\b")
ID_RE = re.compile(r"\b(\d{12})\b")
TOTAL_RE = re.compile(r"(?:итого|total|amount|sum|сумма)\s*[:\-]?\s*([0-9\s,\.]+)", re.IGNORECASE)
NAME_RE = re.compile(r"(?:supplier|company|поставщик|заказчик|исполнитель)\s*[:\-]?\s*([A-Za-zА-Яа-я0-9 .&\"'-]{3,})", re.IGNORECASE)

DOC_NUMBER_PATTERNS = [
    re.compile(r"№\s*([A-Za-zА-Яа-я0-9-]+)"),
    re.compile(r"(?:invoice|contract)\s*(?:no)?\s*[:#-]?\s*([A-Za-zА-Яа-я0-9-]+)", re.IGNORECASE),
    re.compile(r"(?:number)\s*[:#-]?\s*([A-Za-zА-Яа-я0-9-]+)", re.IGNORECASE),
]

SKILL_WORDS = [
    "python", "java", "sql", "docker", "kafka", "postgresql", "spring", "fastapi",
    "аналитик", "backend", "developer", "разработчик"
]

def extract_entities(text: str) -> dict[str, Any]:
    text = clean_text(text)
    date_match = DATE_RE.search(text)
    id_match = ID_RE.search(text)
    total_match = TOTAL_RE.search(text)
    name_match = NAME_RE.search(text)

    number_value = None
    for pattern in DOC_NUMBER_PATTERNS:
        m = pattern.search(text)
        if m:
            number_value = m.group(1)
            break

    found_skills = sorted({word for word in SKILL_WORDS if word.lower() in text.lower()})

    return {
        "date": date_match.group(1) if date_match else None,
        "document_number": number_value,
        "tax_id": id_match.group(1) if id_match else None,
        "total_amount": safe_float(total_match.group(1)) if total_match else None,
        "party_name": name_match.group(1).strip() if name_match else None,
        "skills": found_skills,
    }