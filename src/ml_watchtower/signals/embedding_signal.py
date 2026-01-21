from typing import Dict, Any
import numpy as np
from ml_watchtower.signals.base import BaseSignal


class EmbeddingDriftSignal(BaseSignal):
    """
    Measures drift in embedding space.
    """

    name = "embedding_drift"
    description = "Change in representation space"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        ref_embeddings = context["reference_embeddings"]
        cur_embeddings = context["current_embeddings"]

        ref_mean = np.mean(ref_embeddings, axis=0)
        cur_mean = np.mean(cur_embeddings, axis=0)

        cosine_distance = 1 - (
            np.dot(ref_mean, cur_mean)
            / (np.linalg.norm(ref_mean) * np.linalg.norm(cur_mean))
        )

        return {
            "cosine_distance": float(cosine_distance),
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        return min(1.0, evidence["cosine_distance"])
