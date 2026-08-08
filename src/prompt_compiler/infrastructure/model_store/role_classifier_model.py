"""Model Store: ML Classification Model (Role Classifier)."""

from __future__ import annotations

from typing import Any

from prompt_compiler.infrastructure.config_store.role_confidence_config import RoleConfidenceConfig


class RoleClassifierModel:
    """Trained ML classification model interface for semantic role classification.

    .. note::
        This is currently a **stub** that always returns ``TASK_INTENT``.
        Replace the body of :meth:`predict_roles` with a real scikit-learn
        or PyTorch inference call once a trained model artefact is available
        via :class:`~prompt_compiler.infrastructure.model_store.loader.ModelStore`.

    Args:
        model_path: Path (local or remote) to the serialised model artefact.
                    Ignored by the stub; required once a real model is wired.
        conf: Optional :class:`RoleConfidenceConfig` to control the fallback
              confidence score returned by the stub.
    """

    def __init__(
        self,
        model_path: str | None = None,
        conf: RoleConfidenceConfig | None = None,
    ) -> None:
        self.model_path = model_path
        self.is_loaded = False
        self._conf = conf if conf is not None else RoleConfidenceConfig()

    def predict_roles(self, sentences: list[str]) -> list[dict[str, Any]]:
        """Return role categories and confidence scores per sentence.

        TODO: Replace stub with a real trained model inference call.
              Example with scikit-learn::

                  import joblib
                  model = joblib.load(self.model_path)
                  predictions = model.predict(sentences)
        """
        results = []
        for s in sentences:
            results.append(
                {
                    "text": s,
                    "predicted_role": "TASK_INTENT",  # TODO: real prediction
                    "confidence": self._conf.ml_stub_confidence,
                }
            )
        return results
