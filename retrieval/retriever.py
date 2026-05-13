from unittest.mock import MagicMock

EXPANSIONS = {
    "How does the system handle peak load?": "auto-scaling load balancing horizontal scaling CPU orchestration traffic distribution",
    "What similarity metric is used for search?": "cosine similarity euclidean distance dot product normalized vectors FAISS metric",
    "How do I deploy this to Google Cloud?": "Vertex AI Vector Search Matching Engine GCP production deployment managed service",
}

def build_mock_llm():
    mock = MagicMock()
    def generate(prompt):
        for query, expansion in EXPANSIONS.items():
            if query in prompt:
                r = MagicMock()
                r.text = expansion
                return r
        r = MagicMock()
        r.text = prompt
        return r
    mock.generate_content = generate
    return mock

class RAGRetriever:
    def __init__(self, store, embedder):
        self.store = store
        self.embedder = embedder
        self.llm = build_mock_llm()

    def strategy_a(self, query, top_k=3):
        vec = self.embedder.get_single_embedding(query)
        return self.store.search(vec, top_k)

    def strategy_b(self, query, top_k=3):
        prompt = f"Rewrite for semantic search: '{query}'"
        expanded = self.llm.generate_content(prompt).text
        print(f"  Expanded -> {expanded[:60]}")
        vec = self.embedder.get_single_embedding(expanded)
        return self.store.search(vec, top_k)