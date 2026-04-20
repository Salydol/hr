from src.rules.rule_engine import validate_document


def test_invoice_without_amount_is_warning_or_error():
    result = validate_document("счет", {"date": "10.01.2026"})
    assert result["status"] in {"WARNING", "ERROR"}
    assert any("сумму" in item for item in result["remarks"])


def test_resume_requires_name_and_contact():
    result = validate_document("резюме", {"date": "10.01.2026"})
    assert any("ФИО" in item for item in result["remarks"])
    assert any("контакт" in item for item in result["remarks"])
