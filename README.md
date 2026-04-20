# AstroGuide AI

AstroGuide AI is a simple Retrieval-Augmented Generation (RAG) application focused on astronomy and space science.

It uses:
- **FAISS** for vector similarity search
- **sentence-transformers** for text embeddings
- **Gemini** for grounded answer generation
- **FastAPI** for serving the application as an API

The application retrieves the most relevant local astronomy facts from a small knowledge base and uses them as context for Gemini to generate concise, grounded answers.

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