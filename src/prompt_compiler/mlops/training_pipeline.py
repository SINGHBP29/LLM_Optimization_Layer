"""MLOps & Operations: Model Training Pipeline."""

from __future__ import annotations

from typing import Any

# Default artifact storage root — override via artifact_base_uri parameter.
_DEFAULT_ARTIFACT_BASE_URI = "s3://ml-models"
_DEFAULT_MODEL_VERSION = "v1.0.0"


class ModelTrainingPipeline:
    """Orchestrates dataset preprocessing, training, and evaluation for ML models.

    Args:
        artifact_base_uri: Base URI where trained model artefacts are stored.
                           Defaults to ``s3://ml-models`` — override for local
                           runs or alternative storage backends.
        model_version: Version tag appended to the artefact path.
    """

    def __init__(
        self,
        artifact_base_uri: str = _DEFAULT_ARTIFACT_BASE_URI,
        model_version: str = _DEFAULT_MODEL_VERSION,
    ) -> None:
        self.artifact_base_uri = artifact_base_uri
        self.model_version = model_version

    def run_training_job(
        self, dataset_path: str, model_type: str = "role_classifier"
    ) -> dict[str, Any]:
        """Execute automated model training pipeline.

        TODO: Replace stub metrics with real training loop results.
              Integrate a scikit-learn / PyTorch training loop here and
              compute accuracy from a held-out validation split.

        Args:
            dataset_path: Path to the labelled training dataset.
            model_type: Identifier for the model architecture to train.

        Returns:
            A dict containing training status, model type, dataset path,
            reported accuracy, and the artefact URI.
        """
        artifact_uri = f"{self.artifact_base_uri}/{model_type}/{self.model_version}.pkl"

        # TODO: Replace with real training framework (scikit-learn, PyTorch, etc.)
        #       and compute accuracy from actual evaluation results.
        accuracy: float | None = None  # Set by real training loop

        return {
            "status": "completed",
            "model_type": model_type,
            "dataset": dataset_path,
            "accuracy": accuracy,  # None until a real training loop is wired
            "artifact_uri": artifact_uri,
        }
