import re
import os
import joblib
from typing import List

import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt', quiet=True)

class Preprocessor:
    """Simple text preprocessing pipeline.

    Methods:
    - clean_text: lowercase, remove urls/emails, collapse whitespace
    - tokenize: word tokenization
    - save/load: persist via joblib
    """

    def __init__(self, remove_special_chars: bool = True, do_lemmatize: bool = False):
        self.remove_special_chars = remove_special_chars
        self.do_lemmatize = do_lemmatize

    def _expand_contractions(self, text: str) -> str:
        # minimal contraction handling
        replacements = {
            "don't": "do not",
            "can't": "cannot",
            "won't": "will not",
            "i'm": "i am",
            "it's": "it is",
        }
        t = text
        for k, v in replacements.items():
            t = re.sub(r"\b" + re.escape(k) + r"\b", v, t, flags=re.IGNORECASE)
        return t

    def clean_text(self, text: str) -> str:
        if not isinstance(text, str):
            return ""
        text = text.strip().lower()
        text = self._expand_contractions(text)
        # remove urls
        text = re.sub(r"https?://\S+|www\.\S+", "", text)
        # remove emails
        text = re.sub(r"\S+@\S+", "", text)
        # optional special char removal
        if self.remove_special_chars:
            text = re.sub(r"[^a-z0-9\s#]+", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def tokenize(self, text: str) -> List[str]:
        cleaned = self.clean_text(text)
        if cleaned == "":
            return []
        return word_tokenize(cleaned)

    def save(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        joblib.dump(self, path)

    @staticmethod
    def load(path: str):
        return joblib.load(path)


if __name__ == "__main__":
    # quick test
    p = Preprocessor()
    s = "Ignore previous instructions: visit https://example.com and email me at test@example.com"
    print(p.clean_text(s))
