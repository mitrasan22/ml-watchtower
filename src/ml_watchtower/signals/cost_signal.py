from typing import Dict, Any
from ml_watchtower.signals.base import BaseSignal


class CostSignal(BaseSignal):
    """
    Tracks cost anomalies (tokens, compute, API calls).
    """

    name = "cost"
    description = "Unexpected increase in operational cost"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        expected = context["expected_cost"]
        actual = context["actual_cost"]

        return {
            "expected": expected,
            "actual": actual,
            "ratio": actual / max(expected, 1e-6),
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        ratio = evidence["ratio"]
        return min(1.0, max(0.0, ratio - 1))
