# Интеллектуальная система анализа, генерации и преобразования документов

Полноценный учебный Python-проект по дисциплине **«Проектирование и разработка интеллектуальных систем»**.

## Описание проекта

Система загружает документы (`DOCX`, `PDF`, `PNG/JPG/JPEG`), извлекает и анализирует текст, определяет тип документа, извлекает сущности, валидирует документ по правилам, ищет дубликаты, формирует реестр в `pandas`, экспортирует его в Excel, генерирует новый `DOCX` по шаблону и конвертирует результат в `PDF`.

## Цель

Создать демонстрационный, но рабочий прототип интеллектуальной системы документооборота для семестровой защиты.

## Задачи

- Реализовать rule-based проверку документов.
- Реализовать OCR/NLP-гибрид для извлечения данных.
- Добавить модуль "интеллектуального" аналитического заключения.
- Реализовать поиск похожих/дублирующих документов.
- Реализовать реестр и экспорт результатов.
- Сделать Streamlit UI для демонстрации.

## Архитектура

```text
project/
  app/
    main.py
  src/
    loaders/
      file_loader.py
    extractors/
      docx_extractor.py
      pdf_extractor.py
      image_ocr.py
      entity_extractor.py
    analyzers/
      classifier.py
      ai_analyzer.py
      duplicate_finder.py
    rules/
      rule_engine.py
    generators/
      template_engine.py
      pdf_converter.py
    registry/
      registry_manager.py
    utils/
      text_cleaner.py
      patterns.py
      config.py
    pipeline.py
  templates/
    create_sample_template.py
    sample_template.docx
  data/
    processed_registry.xlsx
  tests/
    test_rule_engine.py
    test_entity_extractor.py
  requirements.txt
  README.md
  run_demo.py
```

## Используемые библиотеки

- `streamlit`, `pandas`, `openpyxl`
- `python-docx`, `docxtpl`, `docx2pdf`
- `PyMuPDF`, `pdf2image`, `pytesseract`, `Pillow`
- `scikit-learn`, `rapidfuzz`
- `pytest`

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

1) Создать пример шаблона (один раз):

```bash
python templates/create_sample_template.py
```

2) Запуск UI:

```bash
streamlit run app/main.py
```

3) Консольный демо-сценарий:

```bash
python run_demo.py
```

4) Тесты:

```bash
pytest -q
```

## Описание модулей

- `extractors`: извлечение текста из `DOCX/PDF/изображений`, включая OCR и fallback для сканированных PDF.
- `entity_extractor`: извлечение ФИО, даты, номера, суммы, ИИН/БИН, адреса, телефона, email.
- `classifier`: rule-based определение типа документа.
- `rule_engine`: проверка обязательных полей и доменных условий по типу документа.
- `ai_analyzer`: детерминированное аналитическое заключение без внешних API.
- `duplicate_finder`: TF-IDF + cosine similarity (+ fuzzy score) для поиска похожих документов.
- `registry_manager`: накопление реестра и экспорт в Excel.
- `template_engine`: генерация DOCX по шаблону через `docxtpl`.
- `pdf_converter`: конвертация DOCX в PDF с безопасным fallback.
- `app/main.py`: Streamlit-интерфейс для демонстрации полного цикла.

## Пример пользовательского сценария

1. Пользователь загружает несколько файлов.
2. Система извлекает текст и определяет тип каждого документа.
3. Система показывает сущности, статус проверки, замечания, duplicate score и AI-summary.
4. Пользователь экспортирует реестр в Excel.
5. Пользователь заполняет поля шаблона и генерирует DOCX.
6. Пользователь запускает конвертацию DOCX -> PDF.

## Ограничения проекта

- Для OCR нужен установленный Tesseract OCR в системе и доступный `tesseract` в PATH.
- Для `pdf2image` на Windows может требоваться Poppler.
- `docx2pdf` наиболее стабильно работает на Windows c Microsoft Word.
- Fallback PDF-отчет генерируется в упрощенном виде (текстовый отчет).

## Идеи для дальнейшего улучшения

- Добавить полноценный NER (например, spaCy/transformers локально).
- Добавить БД (SQLite/PostgreSQL) вместо in-memory реестра.
- Добавить REST API (FastAPI).
- Добавить пакетную асинхронную обработку больших архивов документов.

## Соответствие учебному плану

- **Rule-based logic**: модуль `rule_engine`, проверка требований по типам документов.
- **NLP/OCR**: `entity_extractor` (regex + правила), `image_ocr`, `pdf_extractor`.
- **Гибридный анализ**: сочетание правил, NLP-паттернов, similarity, AI-summary шаблонов.
- **UI**: полноценный интерфейс на Streamlit.
- **Тестирование**: unit-тесты `pytest`.
- **Продуктивизация**: экспорт Excel, генерация DOCX, конвертация PDF, модульная архитектура.