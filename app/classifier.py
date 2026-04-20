from __future__ import annotations
import csv
from pathlib import Path
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from .config import TRAINING_DATA
from .sample_training_data import SAMPLE_TRAINING_DOCUMENTS

class DocumentClassifier:
    def __init__(self) -> None:
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
            ("clf", LogisticRegression(max_iter=1000)),
        ])
        self.is_trained = False

    def bootstrap_training_data(self, path: Path = TRAINING_DATA) -> None:
        if path.exists():
            return
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["label", "text"])
            writer.writerows(SAMPLE_TRAINING_DOCUMENTS)

    def train(self, path: Path = TRAINING_DATA) -> None:
        self.bootstrap_training_data(path)
        texts: list[str] = []
        labels: list[str] = []
        with path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                texts.append(row["text"])
                labels.append(row["label"])
        self.pipeline.fit(texts, labels)
        self.is_trained = True

    def predict(self, text: str) -> dict:
        if not self.is_trained:
            self.train()
        prediction = self.pipeline.predict([text])[0]
        probabilities = self.pipeline.predict_proba([text])[0]
        classes = self.pipeline.classes_
        confidence = max(probabilities)
        return {
            "label": prediction,
            "confidence": float(confidence),
            "scores": {cls: float(probabilities[idx]) for idx, cls in enumerate(classes)},
        }