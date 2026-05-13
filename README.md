# RAG Assessment — Semantic Search Pipeline

## What this does
Compares two retrieval strategies for semantic search:
- **Strategy A**: Direct vector search
- **Strategy B**: AI query expansion + vector search

## Tech Stack
- sentence-transformers (local embeddings)
- FAISS (vector database)
- Python, Pytest

## Run it
```bash
pip install -r requirements.txt
python main.py
pytest tests/ -v
```

## Result
Strategy B scored 0.66 vs Strategy A's 0.21 on GCP deployment query.
