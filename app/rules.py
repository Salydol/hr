from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any

from .config import DATE_EXPIRED_DAYS

@dataclass
class RuleResult:
    passed: bool
    code: str
    message: str

def evaluate_rules(doc_type: str, entities: dict[str, Any], duplicate_score: float | None = None) -> list[dict]:
    now = datetime.now()
    results: list[RuleResult] = []

    has_date = entities.get("date") is not None
    results.append(RuleResult(has_date, "HAS_DATE", "Дата найдена" if has_date else "Дата не найдена"))

    has_number = entities.get("document_number") is not None or doc_type in {"receipt", "other", "resume"}
    results.append(RuleResult(has_number, "HAS_NUMBER", "Номер документа найден" if has_number else "Номер документа не найден"))

    if doc_type in {"invoice", "receipt", "contract"}:
        has_amount = entities.get("total_amount") is not None
        results.append(RuleResult(has_amount, "HAS_AMOUNT", "Сумма найдена" if has_amount else "Сумма не найдена"))

    parsed_date = None
    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        value = entities.get("date")
        if not value:
            break
        try:
            parsed_date = datetime.strptime(value, fmt)
            break
        except ValueError:
            continue

    if parsed_date is not None:
        days_delta = (now - parsed_date).days
        is_fresh = days_delta <= DATE_EXPIRED_DAYS
        results.append(RuleResult(is_fresh, "NOT_EXPIRED", "Документ не просрочен" if is_fresh else "Документ просрочен"))

    if duplicate_score is not None:
        is_not_duplicate = duplicate_score < 0.95
        results.append(RuleResult(is_not_duplicate, "NOT_DUPLICATE", "Документ не является дубликатом" if is_not_duplicate else "Документ очень похож на существующий"))

    return [asdict(item) for item in results]