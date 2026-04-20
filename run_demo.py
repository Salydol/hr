from src.pipeline import DocumentProcessingPipeline


def run_demo() -> None:
    sample_text = (
        "Счет на оплату № 44\n"
        "от 10.02.2026\n"
        "Поставщик: Office Systems LLP\n"
        "БИН 990101400555\n"
        "Итого 56000 KZT\n"
        "Контакт: +77001234567, manager@office.kz"
    )
    pipeline = DocumentProcessingPipeline()
    result = pipeline.process_text("demo_invoice.txt", sample_text)
    print("Результат анализа:")
    print(f"Тип: {result['doc_type']}")
    print(f"Сущности: {result['entities']}")
    print(f"Статус валидации: {result['validation']}")
    export_path = pipeline.export_registry()
    print(f"Excel-реестр сохранен: {export_path}")


if __name__ == "__main__":
    run_demo()