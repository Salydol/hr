from typing import Dict


KEYWORDS: Dict[str, list[str]] = {
    "заявление": ["прошу", "заявление", "обращение", "прошу рассмотреть"],
    "договор": ["договор", "стороны", "предмет договора", "подписи сторон"],
    "счет": ["счет", "итого", "оплат", "поставщик", "invoice"],
    "резюме": ["резюме", "опыт работы", "навыки", "образование", "cv"],
    "жалоба": ["жалоба", "нарушение", "претензия", "прошу принять меры"],
}


def detect_document_type(text: str) -> str:
    normalized = (text or "").lower()
    scores = {doc_type: 0 for doc_type in KEYWORDS}
    for doc_type, words in KEYWORDS.items():
        for word in words:
            if word in normalized:
                scores[doc_type] += 1
    best_type = max(scores, key=scores.get) if scores else "прочее"
    return best_type if scores.get(best_type, 0) > 0 else "прочее"
