from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class TabularAdapter(BaseAdapter):
    """
    Adapter for classical tabular ML systems.
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "reference_distribution": raw_inputs["reference_distribution"],
            "current_distribution": raw_inputs["current_distribution"],
            "outputs": raw_inputs.get("predictions"),
        }
