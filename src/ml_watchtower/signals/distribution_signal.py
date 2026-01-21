from typing import Dict, Any
import numpy as np
from ml_watchtower.signals.base import BaseSignal


class DistributionShiftSignal(BaseSignal):
    """
    Measures distribution shift between reference and current data.
    """

    name = "distribution_shift"
    description = "Statistical distribution change in input data"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        ref = context["reference_distribution"]
        cur = context["current_distribution"]

        shift = float(np.linalg.norm(ref - cur))

        return {
            "shift_magnitude": shift,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        shift = evidence["shift_magnitude"]
        return min(1.0, shift / 10.0)
