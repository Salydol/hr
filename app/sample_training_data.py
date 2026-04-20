from __future__ import annotations

SAMPLE_TRAINING_DOCUMENTS = [
    ("invoice", "Invoice No INV-1001 Date 12.03.2026 Supplier Smart Trade LLP BIN 123456789012 Total 125000 KZT"),
    ("invoice", "Счет на оплату № 44 от 10.02.2026 БИН 990101400555 Итого 56000 KZT Поставщик Office Systems"),
    ("invoice", "Tax invoice number SF-77 date 01.01.2026 company Alfa Service total amount 87500"),
    ("receipt", "Чек Магнум дата 05.03.2026 Итого 8450 KZT касса 4"),
    ("receipt", "Receipt payment completed card purchase amount 12990 KZT date 06/03/2026"),
    ("receipt", "Фискальный чек сумма 2400 дата 11.02.2026 магазин Coffee Point"),
    ("contract", "Contract No 15 signed on 15.01.2026 between Alpha LLP and Beta LLP for software development"),
    ("contract", "Договор № 77 от 21.02.2026 Заказчик Gamma Исполнитель Delta сумма 450000"),
    ("contract", "Service agreement dated 03-03-2026 parties Orion LLC and Vega LLC term 12 months"),
    ("resume", "Resume Python backend developer 3 years experience FastAPI PostgreSQL Docker"),
    ("resume", "CV Java developer Spring Boot Kafka 5 years experience education Nazarbayev University"),
    ("resume", "Резюме аналитик данных Python SQL Power BI опыт 2 года"),
    ("other", "Meeting notes for internal planning session roadmap sprint tasks and owners"),
    ("other", "General letter about office schedule and holiday notice"),
    ("other", "Free form text without strong document attributes"),
]