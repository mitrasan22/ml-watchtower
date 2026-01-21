from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class VisionAdapter(BaseAdapter):
    """
    Adapter for computer vision models.
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "reference_embeddings": raw_inputs["reference_embeddings"],
            "current_embeddings": raw_inputs["current_embeddings"],
            "outputs": raw_inputs.get("predictions"),
        }
