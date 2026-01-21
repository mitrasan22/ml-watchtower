from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class LLMAdapter(BaseAdapter):
    """
    Adapter for LLM calls.
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "outputs": raw_inputs["responses"],
            "baseline_latency_ms": raw_inputs["baseline_latency_ms"],
            "current_latency_ms": raw_inputs["current_latency_ms"],
            "expected_cost": raw_inputs["expected_cost"],
            "actual_cost": raw_inputs["actual_cost"],
        }
