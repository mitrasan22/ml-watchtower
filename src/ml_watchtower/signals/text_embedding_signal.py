from typing import Dict, Any
import numpy as np


class TextEmbeddingStabilitySignal:
    """
    Measures stability of generated text outputs
    using their embedding representations.

    Works for RAG / LLM outputs.
    """

    name = "answer_embedding_stability"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Expects:
        - context["reference_answer_embeddings"]: np.ndarray [N, D]
        - context["current_answer_embeddings"]: np.ndarray [N, D]
        """

        ref = context["reference_answer_embeddings"]
        cur = context["current_answer_embeddings"]

        # Mean embeddings
        ref_mean = np.mean(ref, axis=0)
        cur_mean = np.mean(cur, axis=0)

        # Cosine distance
        num = np.dot(ref_mean, cur_mean)
        denom = (
            np.linalg.norm(ref_mean) * np.linalg.norm(cur_mean) + 1e-8
        )

        cosine_similarity = num / denom
        cosine_distance = 1.0 - cosine_similarity

        return {
            "cosine_distance": float(cosine_distance),
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        """
        Map cosine distance → severity [0,1]
        """
        d = evidence["cosine_distance"]

        if d < 0.1:
            return 0.0
        elif d < 0.3:
            return 0.5
        else:
            return 1.0
