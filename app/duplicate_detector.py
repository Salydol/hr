from __future__ import annotations
import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .config import PROCESSED_CSV

class DuplicateDetector:
    def __init__(self, processed_csv: Path = PROCESSED_CSV) -> None:
        self.processed_csv = processed_csv

    def _read_corpus(self) -> list[str]:
        if not self.processed_csv.exists():
            return []
        texts: list[str] = []
        with self.processed_csv.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get("raw_text"):
                    texts.append(row["raw_text"])
        return texts

    def similarity_to_existing(self, new_text: str) -> float:
        corpus = self._read_corpus()
        if not corpus:
            return 0.0
        docs = corpus + [new_text]
        vectorizer = TfidfVectorizer()
        matrix = vectorizer.fit_transform(docs)
        similarities = cosine_similarity(matrix[-1], matrix[:-1])[0]
        return float(similarities.max()) if len(similarities) else 0.0