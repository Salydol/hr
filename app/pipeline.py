from __future__ import annotations
import csv
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from .classifier import DocumentClassifier
from .config import EXPORTS_DIR, PROCESSED_CSV, PROCESSED_DIR
from .duplicate_detector import DuplicateDetector
from .nlp_module import extract_entities
from .rules import evaluate_rules
from .utils import ensure_directories

class DocumentPipeline:
    def __init__(self) -> None:
        self.classifier = DocumentClassifier()
        self.detector = DuplicateDetector()
        ensure_directories(PROCESSED_DIR, EXPORTS_DIR)
        self._bootstrap_storage()

    def _bootstrap_storage(self) -> None:
        if PROCESSED_CSV.exists():
            return
        with PROCESSED_CSV.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "timestamp", "doc_type", "confidence", "duplicate_score",
                "date", "document_number", "tax_id", "total_amount",
                "party_name", "raw_text"
            ])

    def process_text(self, text: str) -> dict[str, Any]:
        prediction = self.classifier.predict(text)
        entities = extract_entities(text)
        duplicate_score = self.detector.similarity_to_existing(text)
        rules = evaluate_rules(prediction["label"], entities, duplicate_score)

        result = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "doc_type": prediction["label"],
            "confidence": round(prediction["confidence"], 4),
            "scores": prediction["scores"],
            "duplicate_score": round(duplicate_score, 4),
            "entities": entities,
            "rules": rules,
            "raw_text": text,
        }
        self._append_result(result)
        return result

    def _append_result(self, result: dict[str, Any]) -> None:
        with PROCESSED_CSV.open("a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                result["timestamp"],
                result["doc_type"],
                result["confidence"],
                result["duplicate_score"],
                result["entities"].get("date"),
                result["entities"].get("document_number"),
                result["entities"].get("tax_id"),
                result["entities"].get("total_amount"),
                result["entities"].get("party_name"),
                result["raw_text"],
            ])

    def export_excel(self) -> Path:
        df = pd.read_csv(PROCESSED_CSV)
        output = EXPORTS_DIR / "processed_documents_export.xlsx"
        df.to_excel(output, index=False)
        return output