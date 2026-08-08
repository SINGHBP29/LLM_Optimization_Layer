"""Infrastructure: Model Store Interface.

Provides pluggable interfaces for loading local NLP models, embedding models,
or optional fine-tuned intent classification models.
"""

from __future__ import annotations

from typing import Any, Protocol


class MLModelArtifact(Protocol):
    """Protocol for trained ML model artifacts."""

    model_name: str
    version: str

    def predict(self, inputs: list[str]) -> list[Any]:
        ...


class ModelStore:
    """Registry and loader for ML models and local NLP artifacts."""

    def __init__(self) -> None:
        self._models: dict[str, MLModelArtifact] = {}

    def register_model(self, name: str, artifact: MLModelArtifact) -> None:
        self._models[name.lower()] = artifact

    def get_model(self, name: str) -> MLModelArtifact | None:
        return self._models.get(name.lower())

    def is_model_loaded(self, name: str) -> bool:
        return name.lower() in self._models
