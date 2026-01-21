from typing import Dict, Any
from ml_watchtower.signals.base import BaseSignal


class LatencySignal(BaseSignal):
    """
    Monitors latency regressions.
    """

    name = "latency"
    description = "Inference or generation latency regression"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        baseline = context["baseline_latency_ms"]
        current = context["current_latency_ms"]

        delta = current - baseline

        return {
            "baseline_ms": baseline,
            "current_ms": current,
            "delta_ms": delta,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        delta = evidence["delta_ms"]
        return min(1.0, max(0.0, delta / evidence["baseline_ms"]))
