"""Model Store: Embedding Model (Local Sentence Embeddings)."""

from __future__ import annotations


class LocalEmbeddingModel:
    """Local embedding model interface (e.g. TF-IDF or SentenceTransformers)."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2") -> None:
        self.model_name = model_name

    def encode(self, texts: list[str]) -> list[list[float]]:
        """Encode text units into dense vector embeddings."""
        # Lightweight dummy vector for testing
        return [[0.1] * 64 for _ in texts]
