import faiss

from app.data_loader import load_documents
from app.embedder import Embedder


class RAGPipeline:

    def __init__(self, top_k: int = 3):

        self.top_k = top_k
        self.documents = load_documents()
        self.embedder = Embedder()

        # Convert all document chunks into vector embeddings.
        self.document_embeddings = self.embedder.embed(self.documents)

        # Embedding dimension = number of columns in the embedding matrix.
        embedding_dim = self.document_embeddings.shape[1]

        self.index = faiss.IndexFlatL2(embedding_dim)

        # Add all document embeddings to the FAISS index.
        self.index.add(self.document_embeddings)

    def retrieve(self, query: str, k: int | None = None) -> list[dict]:

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if k is None:
            k = self.top_k

        query_embedding = self.embedder.embed([query])

        distances, indices = self.index.search(query_embedding, k)

        results = []
        for rank, (doc_index, distance) in enumerate(zip(indices[0], distances[0]), start=1):
            results.append({
                "rank": rank,
                "text": self.documents[doc_index],
                "distance": float(distance)
            })

        return results