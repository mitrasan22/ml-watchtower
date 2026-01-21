from typing import Dict, Any
import numpy as np
from ml_watchtower.signals.base import BaseSignal


class OutputStabilitySignal(BaseSignal):
    """
    Detects instability or collapse in outputs.
    """

    name = "output_stability"
    description = "Unexpected variance or collapse in model outputs"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        outputs = context["outputs"]

        variance = float(np.var(outputs))
        entropy = float(-np.mean(np.log(np.clip(outputs, 1e-8, 1))))

        return {
            "variance": variance,
            "entropy": entropy,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        if evidence["entropy"] < 0.2:
            return 0.9
        return min(1.0, evidence["variance"])
