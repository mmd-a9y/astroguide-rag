# AstroGuide AI

AstroGuide AI is a simple Retrieval-Augmented Generation (RAG) application focused on astronomy and space science.

Retrieves relevant space facts using vector search (FAISS) and generates grounded answers using an LLM.

It uses:
- **FAISS** for vector similarity search
- **sentence-transformers** for text embeddings
- **Gemini** for grounded answer generation
- **FastAPI** for serving the application as an API
- **Docker** for containerization

---

# Features

- Local astronomy knowledge base
- Semantic retrieval with FAISS
- Prompt-engineered grounded answering
- FastAPI endpoint for question answering
- Easy local development setup
- Ready for Docker and Cloud Run deployment

---

# Project Structure

astroguide-rag/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── prompts.py
│   ├── data_loader.py
│   ├── embedder.py
│   └── rag_pipeline.py
├── data/
│   └── space_docs.txt
├── requirements.txt
└── Dockerfile

