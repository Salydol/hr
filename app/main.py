from datetime import datetime
from pathlib import Path

import streamlit as st

from src.extractors.image_ocr import get_ocr_diagnostics
from src.generators.pdf_converter import convert_docx_to_pdf
from src.generators.template_repository import ensure_template_store, list_available_templates
from src.generators.template_engine import render_docx_template
from src.pipeline import DocumentProcessingPipeline
from templates.create_sample_template import create_default_templates

st.set_page_config(page_title="Интеллектуальная система документов", layout="wide")
st.title("Интеллектуальная система анализа, генерации и преобразования документов")

ENTITY_LABELS = {
    "fio": "ФИО",
    "date": "Дата",
    "doc_number": "Номер документа",
    "amount": "Сумма",
    "iin_bin": "ИИН/БИН",
    "address": "Адрес",
    "phone": "Телефон",
    "email": "Email",
}

if "pipeline" not in st.session_state:
    st.session_state.pipeline = DocumentProcessingPipeline()
if "last_generated_docx" not in st.session_state:
    st.session_state.last_generated_docx = None
if "last_entities" not in st.session_state:
    st.session_state.last_entities = {}
if "last_summary" not in st.session_state:
    st.session_state.last_summary = ""

pipeline = st.session_state.pipeline

ensure_template_store("templates")
ocr_diag = get_ocr_diagnostics()
if "недоступен" in ocr_diag.lower():
    st.warning(ocr_diag)
else:
    st.caption(ocr_diag)

uploaded_files = st.file_uploader(
    "Загрузите DOCX / PDF / PNG / JPG / JPEG",
    type=["docx", "pdf", "png", "jpg", "jpeg"],
    accept_multiple_files=True,
)

if st.button("Обработать документы"):
    for uploaded in uploaded_files or []:
        result = pipeline.process(uploaded.name, uploaded.read())
        st.session_state.last_entities = result["entities"]
        st.session_state.last_summary = result["summary"]
        with st.expander(f"Результат: {uploaded.name}", expanded=False):
            st.write(f"Определенный тип документа: **{result['doc_type']}**")
            st.write(f"Статус проверки: **{result['validation']['status']}**")
            if result["duplicate_file"]:
                st.write(f"Возможный дубликат: `{result['duplicate_file']}` ({result['duplicate_score']}%)")
            pretty_entities = {ENTITY_LABELS.get(key, key): value for key, value in result["entities"].items()}
            st.json(pretty_entities)
            if result["validation"]["remarks"]:
                st.warning("\n".join(result["validation"]["remarks"]))
            if not result["text"]:
                st.error("Текст не распознан. Проверьте, что установлен Tesseract OCR и языковые пакеты `rus`/`eng`.")
            st.text_area("Извлеченный текст", value=result["text"], height=180, key=f"text_{uploaded.name}")
            st.info(result["summary"])

st.subheader("Таблица-реестр")
registry_df = pipeline.registry.to_dataframe()
if not registry_df.empty:
    st.dataframe(registry_df, use_container_width=True)
    if st.button("Экспортировать в Excel"):
        output = pipeline.export_registry()
        st.success(f"Реестр сохранен: {output}")
else:
    st.caption("Записей пока нет.")

st.subheader("Генерация DOCX по шаблону")
user_template = st.file_uploader("Добавить пользовательский шаблон DOCX", type=["docx"], key="template")
if user_template:
    custom_path = Path("templates") / f"custom_{user_template.name}"
    custom_path.write_bytes(user_template.read())
    st.success(f"Шаблон добавлен в базу: {custom_path.name}")

if st.button("Создать набор стандартных шаблонов"):
    create_default_templates("templates")
    st.success("Стандартные шаблоны созданы/обновлены.")

template_options = list_available_templates("templates")
template_labels = [name for name, _ in template_options]
selected_label = st.selectbox("Выберите шаблон документа", template_labels)
selected_template_path = dict(template_options).get(selected_label)

last_entities = st.session_state.last_entities
fio = st.text_input("ФИО", value=last_entities.get("fio") or "")
doc_date = st.text_input("Дата", value=last_entities.get("date") or datetime.now().strftime("%d.%m.%Y"))
doc_number = st.text_input("Номер документа", value=last_entities.get("doc_number") or "")
amount = st.text_input("Сумма", value=last_entities.get("amount") or "")
iin_bin = st.text_input("ИИН/БИН", value=last_entities.get("iin_bin") or "")
summary = st.text_area("Краткое заключение", value=st.session_state.last_summary)

if st.button("Сгенерировать DOCX"):
    if not selected_template_path:
        st.error("Не выбран шаблон для генерации.")
        st.stop()
    output_docx = Path("data") / f"generated_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    context = {
        "fio": fio,
        "date": doc_date,
        "doc_number": doc_number,
        "amount": amount,
        "iin_bin": iin_bin,
        "summary": summary,
    }
    try:
        path = render_docx_template(str(selected_template_path), context, str(output_docx))
        st.session_state.last_generated_docx = path
        st.success(f"DOCX сформирован: {path}")
    except Exception as exc:
        st.error(f"Ошибка генерации DOCX: {exc}")

if st.button("Конвертировать последний DOCX в PDF"):
    if not st.session_state.last_generated_docx:
        st.warning("Сначала сгенерируйте DOCX.")
    else:
        pdf_path = str(Path(st.session_state.last_generated_docx).with_suffix(".pdf"))
        ok, message = convert_docx_to_pdf(st.session_state.last_generated_docx, pdf_path)
        if ok:
            st.success(f"PDF успешно создан: {message}")
        else:
            st.warning(message)