from datetime import datetime
from typing import Dict, List


def _parse_date(date_value: str):
    if not date_value:
        return None
    for fmt in ("%d.%m.%Y", "%d-%m-%Y", "%d/%m/%Y", "%d.%m.%y"):
        try:
            return datetime.strptime(date_value, fmt).date()
        except ValueError:
            continue
    return None


def validate_document(doc_type: str, entities: Dict[str, str]) -> Dict:
    remarks: List[str] = []
    required_fields = {"date": "Не найдена дата"}
    for key, message in required_fields.items():
        if not entities.get(key):
            remarks.append(message)

    parsed_date = _parse_date(entities.get("date") or "")
    if doc_type in {"заявление", "счет"} and parsed_date:
        if parsed_date < datetime.now().date().replace(year=datetime.now().year - 2):
            remarks.append("Дата документа устарела более чем на 2 года")

    if doc_type == "счет" and not entities.get("amount"):
        remarks.append("Для счета обязательно указать сумму")
    if doc_type == "договор":
        if not entities.get("doc_number"):
            remarks.append("Для договора обязателен номер")
        if not entities.get("date"):
            remarks.append("Для договора обязательна дата")
    if doc_type == "резюме":
        if not entities.get("fio"):
            remarks.append("Для резюме обязательно ФИО")
        if not (entities.get("phone") or entities.get("email")):
            remarks.append("Для резюме нужен хотя бы один контакт")

    status = "OK" if not remarks else "WARNING" if len(remarks) <= 2 else "ERROR"
    return {"status": status, "remarks": remarks}
