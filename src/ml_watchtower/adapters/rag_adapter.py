from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class RAGAdapter(BaseAdapter):
    """
    Adapter for Retrieval-Augmented Generation systems.
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            # Retrieval drift
            "reference_embeddings": raw_inputs["reference_retrieval_embeddings"],
            "current_embeddings": raw_inputs["current_retrieval_embeddings"],

            # Answer stability (embedding-based)
            "reference_answer_embeddings": raw_inputs["reference_answer_embeddings"],
            "current_answer_embeddings": raw_inputs["current_answer_embeddings"],

            # Latency
            "baseline_latency_ms": raw_inputs["baseline_latency_ms"],
            "current_latency_ms": raw_inputs["current_latency_ms"],
        }
