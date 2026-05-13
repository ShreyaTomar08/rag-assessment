from sentence_transformers import SentenceTransformer
import numpy as np

class MockGeckoEmbedder:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def get_embeddings(self, texts):
        return self.model.encode(texts, normalize_embeddings=True)

    def get_single_embedding(self, text):
        return self.get_embeddings([text])[0]