from typing import Dict, Any
from ml_watchtower.signals.base import BaseSignal


class StabilitySignal(BaseSignal):
    """
    Generic stability signal for oscillations, divergence, crashes.
    """

    name = "stability"
    description = "System or learning instability"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        crashes = context.get("crash_count", 0)
        nan_events = context.get("nan_events", 0)

        return {
            "crashes": crashes,
            "nan_events": nan_events,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        if evidence["crashes"] > 0:
            return 1.0
        if evidence["nan_events"] > 0:
            return 0.8
        return 0.0
