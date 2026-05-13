import pytest
import numpy as np
from data.corpus import DOCUMENTS
from embeddings.embedder import MockGeckoEmbedder
from storage.vector_store import FAISSVectorStore
from retrieval.retriever import RAGRetriever

@pytest.fixture
def pipeline():
    embedder = MockGeckoEmbedder()
    store = FAISSVectorStore()
    store.add_documents(DOCUMENTS, embedder)
    return RAGRetriever(store, embedder)

def test_embedding_shape():
    e = MockGeckoEmbedder()
    assert e.get_embeddings(["test"]).shape == (1, 384)

def test_embeddings_normalized():
    e = MockGeckoEmbedder()
    vec = e.get_single_embedding("hello")
    assert abs(np.linalg.norm(vec) - 1.0) < 1e-5

def test_strategy_a(pipeline):
    results = pipeline.strategy_a("peak load")
    assert len(results) == 3

def test_strategy_b(pipeline):
    results = pipeline.strategy_b("How does the system handle peak load?")
    assert len(results) == 3

def test_scores_valid(pipeline):
    for r in pipeline.strategy_a("scaling"):
        assert 0.0 <= r["score"] <= 1.0