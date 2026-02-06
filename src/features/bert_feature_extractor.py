import os
import numpy as np
import joblib
from typing import List, Union

from transformers import AutoTokenizer, AutoModel
import torch


class BertFeatureExtractor:
    """Extract BERT embeddings from text using a pre-trained model.
    
    Uses 'distilbert-base-uncased' by default for fast inference.
    """

    def __init__(self, model_name: str = 'distilbert-base-uncased'):
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name)
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model.to(self.device)
        self.model.eval()

    def _mean_pooling(self, model_output, attention_mask):
        """Mean pooling to get sentence embedding from token embeddings."""
        token_embeddings = model_output[0]
        input_mask_expanded = attention_mask.unsqueeze(-1).expand(token_embeddings.size()).float()
        sum_embeddings = torch.sum(token_embeddings * input_mask_expanded, 1)
        sum_mask = torch.clamp(input_mask_expanded.sum(1), min=1e-9)
        return sum_embeddings / sum_mask

    def transform(self, texts: List[str], batch_size: int = 32) -> np.ndarray:
        """Transform texts to BERT embeddings."""
        embeddings = []
        with torch.no_grad():
            for i in range(0, len(texts), batch_size):
                batch = texts[i:i + batch_size]
                encoded = self.tokenizer(
                    batch,
                    padding=True,
                    truncation=True,
                    max_length=128,
                    return_tensors='pt'
                )
                encoded = {k: v.to(self.device) for k, v in encoded.items()}
                output = self.model(**encoded)
                batch_embs = self._mean_pooling(output, encoded['attention_mask'])
                embeddings.append(batch_embs.cpu().numpy())
        return np.vstack(embeddings)

    def save(self, path: str):
        """Save model and tokenizer."""
        os.makedirs(path, exist_ok=True)
        self.model.save_pretrained(path)
        self.tokenizer.save_pretrained(path)

    @staticmethod
    def load(path: str):
        """Load model and tokenizer from directory."""
        inst = BertFeatureExtractor(model_name=path)
        return inst
