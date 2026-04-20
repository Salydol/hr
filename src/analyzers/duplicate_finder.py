from typing import List, Tuple

from rapidfuzz import fuzz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DuplicateFinder:
    def __init__(self, threshold: float = 0.8):
        self.threshold = threshold
        self.texts: List[str] = []
        self.file_names: List[str] = []

    def compare(self, text: str) -> Tuple[float, str | None]:
        if not self.texts:
            return 0.0, None
        corpus = self.texts + [text]
        matrix = TfidfVectorizer().fit_transform(corpus)
        similarities = cosine_similarity(matrix[-1], matrix[:-1])[0]
        best_idx = int(similarities.argmax())
        tfidf_score = float(similarities[best_idx])
        fuzzy_score = fuzz.token_set_ratio(text, self.texts[best_idx]) / 100.0
        final_score = (tfidf_score * 0.7) + (fuzzy_score * 0.3)
        return final_score, self.file_names[best_idx]

    def add(self, file_name: str, text: str) -> None:
        self.file_names.append(file_name)
        self.texts.append(text or "")
