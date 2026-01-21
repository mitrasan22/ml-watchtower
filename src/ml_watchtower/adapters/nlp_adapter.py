from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class NLPAdapter(BaseAdapter):
    """
    Adapter for NLP models (non-LLM).
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "reference_embeddings": raw_inputs["reference_embeddings"],
            "current_embeddings": raw_inputs["current_embeddings"],
            "outputs": raw_inputs.get("predictions"),
        }
