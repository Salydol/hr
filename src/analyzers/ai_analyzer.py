from typing import Dict, List


def _quality_score(issues: List[str], text_length: int) -> int:
    score = 100
    score -= min(len(issues) * 12, 60)
    if text_length < 200:
        score -= 10
    return max(score, 0)


def build_ai_conclusion(text: str, doc_type: str, entities: Dict[str, str], validation: Dict) -> str:
    short = (text or "").strip().replace("\n", " ")
    summary = short[:240] + ("..." if len(short) > 240 else "")
    issues = validation.get("remarks", [])
    score = _quality_score(issues, len(text or ""))
    quality = "Высокое" if score >= 80 else "Среднее" if score >= 55 else "Низкое"
    risks = ", ".join(issues[:3]) if issues else "Критичных замечаний не выявлено"
    return (
        f"Краткое содержание: {summary or 'Текст не извлечен.'}\n"
        f"Тип документа: {doc_type}. Найденные реквизиты: "
        f"ФИО={entities.get('fio') or 'нет'}, номер={entities.get('doc_number') or 'нет'}, "
        f"дата={entities.get('date') or 'нет'}.\n"
        f"Риски/замечания: {risks}.\n"
        f"Оценка качества документа: {quality} ({score}/100)."
    )
