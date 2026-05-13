import faiss
import numpy as np

class FAISSVectorStore:
    def __init__(self, embedding_dim=384):
        self.index = faiss.IndexFlatIP(embedding_dim)
        self.documents = []

    def add_documents(self, docs, embedder):
        texts = [doc["text"] for doc in docs]
        embeddings = embedder.get_embeddings(texts).astype("float32")
        self.index.add(embeddings)
        self.documents.extend(docs)
        print(f"Ingested {len(docs)} documents")

    def search(self, query_vector, top_k=3):
        query = query_vector.reshape(1, -1).astype("float32")
        scores, indices = self.index.search(query, top_k)
        results = []
        for rank, (score, idx) in enumerate(zip(scores[0], indices[0])):
            results.append({
                "rank": rank + 1,
                "score": round(float(score), 4),
                "text": self.documents[idx]["text"]
            })
        return results
    