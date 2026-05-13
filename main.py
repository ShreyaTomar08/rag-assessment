from data.corpus import DOCUMENTS
from embeddings.embedder import MockGeckoEmbedder
from storage.vector_store import FAISSVectorStore
from retrieval.retriever import RAGRetriever
from benchmark.benchmarker import Benchmarker

embedder = MockGeckoEmbedder()
store = FAISSVectorStore()
store.add_documents(DOCUMENTS, embedder)
retriever = RAGRetriever(store, embedder)
benchmarker = Benchmarker(retriever)
report = benchmarker.run()
benchmarker.save(report)