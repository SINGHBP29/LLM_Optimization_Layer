"""MLOps & Operations: A/B Testing."""

from __future__ import annotations

import random


class ABTestingRouter:
    """Routes traffic between experimental prompt optimization variants."""

    def __init__(self, experiment_name: str, variant_a_weight: float = 0.5) -> None:
        self.experiment_name = experiment_name
        self.variant_a_weight = variant_a_weight

    def assign_variant(self, user_id: str) -> str:
        """Assign prompt variant 'A' (baseline) or 'B' (experimental)."""
        # Hash user_id for deterministic assignment
        val = (hash(user_id) % 100) / 100.0
        return "variant_a" if val < self.variant_a_weight else "variant_b"
