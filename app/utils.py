from __future__ import annotations
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

DATE_PATTERNS = [
    "%d.%m.%Y",
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%d-%m-%Y",
]

def ensure_directories(*paths: Path) -> None:
    for path in paths:
        path.mkdir(parents=True, exist_ok=True)

def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def save_json(path: Path, payload: Any) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

def clean_text(text: str) -> str:
    text = text.replace("\xa0", " ").replace("\ufeff", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def try_parse_date(text: str) -> datetime | None:
    for pattern in DATE_PATTERNS:
        try:
            return datetime.strptime(text, pattern)
        except ValueError:
            continue
    return None

def safe_float(value: str | None) -> float | None:
    if not value:
        return None
    normalized = value.replace(" ", "").replace(",", ".")
    normalized = re.sub(r"[^0-9.]", "", normalized)
    if not normalized:
        return None
    try:
        return float(normalized)
    except ValueError:
        return None