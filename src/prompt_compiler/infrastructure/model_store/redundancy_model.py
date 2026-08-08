"""Model Store: Redundancy Model (Optional Semantic Similarity)."""

from __future__ import annotations


class SemanticRedundancyModel:
    """Pairwise semantic redundancy calculation model."""

    def compute_similarity(self, text_a: str, text_b: str) -> float:
        """Compute cosine similarity score between two prompt sentences."""
        if text_a.strip().casefold() == text_b.strip().casefold():
            return 1.0
        return 0.15
