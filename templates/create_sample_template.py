from pathlib import Path

from docx import Document


def _build_template(title: str, subtitle: str, path: Path) -> None:
    doc = Document()
    doc.add_heading(title, level=1)
    doc.add_paragraph(subtitle)
    doc.add_paragraph("ФИО: {{fio}}")
    doc.add_paragraph("Дата: {{date}}")
    doc.add_paragraph("Номер документа: {{doc_number}}")
    doc.add_paragraph("Сумма: {{amount}}")
    doc.add_paragraph("ИИН/БИН: {{iin_bin}}")
    doc.add_paragraph("Краткое заключение: {{summary}}")
    doc.save(path)


def create_template(path: str = "templates/sample_template.docx") -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    _build_template("Универсальный шаблон документа", "Базовый шаблон для любого документа.", output)


def create_default_templates(base_dir: str = "templates") -> None:
    templates_path = Path(base_dir)
    templates_path.mkdir(parents=True, exist_ok=True)
    _build_template(
        "Шаблон: Договор",
        "Разделы для заполнения договорных реквизитов.",
        templates_path / "contract_template.docx",
    )
    _build_template(
        "Шаблон: Счет",
        "Форма для выставления счета и реквизитов оплаты.",
        templates_path / "invoice_template.docx",
    )
    _build_template(
        "Шаблон: Заявление",
        "Стандартная форма заявления.",
        templates_path / "statement_template.docx",
    )
    create_template(str(templates_path / "sample_template.docx"))


if __name__ == "__main__":
    create_default_templates()
