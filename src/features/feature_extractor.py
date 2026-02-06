import os
import joblib
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer


class TfidfFeatureExtractor:
    def __init__(self, max_features: int = 5000, ngram_range=(1, 3)):
        self.max_features = max_features
        self.ngram_range = ngram_range
        self.vectorizer = TfidfVectorizer(max_features=self.max_features, ngram_range=self.ngram_range)

    def fit(self, texts: Iterable[str]):
        self.vectorizer.fit(texts)

    def transform(self, texts: Iterable[str]):
        return self.vectorizer.transform(texts)

    def fit_transform(self, texts: Iterable[str]):
        return self.vectorizer.fit_transform(texts)

    def save(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(self.vectorizer, path)

    @staticmethod
    def load(path: str):
        vec = joblib.load(path)
        inst = TfidfFeatureExtractor()
        inst.vectorizer = vec
        return inst
