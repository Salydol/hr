from pathlib import Path
from typing import Dict

from src.analyzers.ai_analyzer import build_ai_conclusion
from src.analyzers.classifier import detect_document_type
from src.analyzers.duplicate_finder import DuplicateFinder
from src.extractors.docx_extractor import extract_docx_text
from src.extractors.entity_extractor import extract_entities
from src.extractors.image_ocr import extract_text_from_image
from src.extractors.pdf_extractor import extract_pdf_text
from src.registry.registry_manager import RegistryManager
from src.rules.rule_engine import validate_document
from src.utils.config import DEFAULT_REGISTRY_PATH


class DocumentProcessingPipeline:
    def __init__(self):
        self.registry = RegistryManager()
        self.duplicates = DuplicateFinder()

    def extract_text(self, file_name: str, file_bytes: bytes) -> str:
        ext = Path(file_name).suffix.lower()
        if ext == ".docx":
            return extract_docx_text(file_bytes=file_bytes)
        if ext == ".pdf":
            return extract_pdf_text(file_bytes=file_bytes)
        if ext in {".png", ".jpg", ".jpeg"}:
            return extract_text_from_image(file_bytes=file_bytes)
        return ""

    def process(self, file_name: str, file_bytes: bytes) -> Dict:
        text = self.extract_text(file_name, file_bytes)
        return self.process_text(file_name, text)

    def process_text(self, file_name: str, text: str) -> Dict:
        doc_type = detect_document_type(text)
        entities = extract_entities(text)
        validation = validate_document(doc_type, entities)
        duplicate_score, duplicate_file = self.duplicates.compare(text)
        summary = build_ai_conclusion(text, doc_type, entities, validation)
        self.duplicates.add(file_name, text)

        record = {
            "file_name": file_name,
            "file_type": Path(file_name).suffix.lower().lstrip("."),
            "detected_doc_type": doc_type,
            "extracted_fio": entities.get("fio"),
            "extracted_date": entities.get("date"),
            "extracted_number": entities.get("doc_number"),
            "extracted_amount": entities.get("amount"),
            "extracted_iin_bin": entities.get("iin_bin"),
            "validation_status": validation["status"],
            "warnings_count": len(validation["remarks"]),
            "duplicate_score": round(duplicate_score * 100, 2),
            "summary": summary,
        }
        self.registry.add_record(record)
        return {
            "text": text,
            "doc_type": doc_type,
            "entities": entities,
            "validation": validation,
            "duplicate_score": record["duplicate_score"],
            "duplicate_file": duplicate_file,
            "summary": summary,
            "record": record,
        }

    def export_registry(self, path: str | None = None) -> str:
        return self.registry.export_excel(path or str(DEFAULT_REGISTRY_PATH))
