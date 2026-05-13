# Retrieval Benchmark: Strategy A vs Strategy B

## Query 1: "How does the system handle peak load?"

| Rank | Strategy A (Raw) | Strategy B (Expanded) |
|------|-----------------|----------------------|
| 1 | 0.6216 - The system uses horizontal auto-scaling... | 0.7092 - The system uses horizontal auto-scaling... |
| 2 | 0.2474 - Production RAG systems require chunking... | 0.2127 - Production RAG systems require chunking... |
| 3 | 0.1271 - RAG pipelines combine retrieval... | 0.2009 - Vertex AI Vector Search is Google Cloud... |

## Query 2: "What similarity metric is used for search?"

| Rank | Strategy A (Raw) | Strategy B (Expanded) |
|------|-----------------|----------------------|
| 1 | 0.5769 - FAISS is an efficient library... | 0.6834 - FAISS is an efficient library... |
| 2 | 0.4758 - Cosine similarity measures the angle... | 0.6290 - Cosine similarity measures the angle... |
| 3 | 0.4298 - Vertex AI Vector Search... | 0.3076 - Vertex AI Vector Search... |

## Query 3: "How do I deploy this to Google Cloud?"

| Rank | Strategy A (Raw) | Strategy B (Expanded) |
|------|-----------------|----------------------|
| 1 | 0.2193 - Vertex AI Vector Search... | 0.6672 - Vertex AI Vector Search... |
| 2 | 0.1498 - The system uses horizontal auto-scaling... | 0.3192 - Production RAG systems... |
| 3 | 0.0518 - Production RAG systems... | 0.2561 - FAISS is an efficient library... |

## Key Finding
Query 3 shows the biggest improvement — Strategy A score was 0.21 
but Strategy B score jumped to 0.66. Query expansion works best 
when the user query is vague or uses different words than the documents.

## Similarity Metric Choice
Cosine similarity was chosen over Euclidean distance because:
- It is scale-invariant — document length does not affect the score
- Works better for text embeddings
- When vectors are normalized, cosine similarity equals dot product
- FAISS IndexFlatIP performs fast exact search on normalized vectors

## Production Migration to Vertex AI
To migrate this pipeline to production on Google Cloud:
1. Replace MockGeckoEmbedder with vertexai TextEmbeddingModel (textembedding-gecko)
2. Replace FAISSVectorStore with Vertex AI Vector Search (Matching Engine)
3. Replace build_mock_llm with vertexai GenerativeModel (gemini-pro)
4. Deploy on Cloud Run or Vertex AI Endpoints