from typing import Dict, Any

from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.signals.distribution_signal import DistributionShiftSignal
from ml_watchtower.signals.output_signal import OutputStabilitySignal


class StatisticalMonitor(BaseMonitor):
    """
    Library-agnostic statistical monitoring.
    """

    def __init__(self):
        self.dist_signal = DistributionShiftSignal()
        self.output_signal = OutputStabilitySignal()

    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        results = {}

        dist_evidence = self.dist_signal.compute(context)
        results[self.dist_signal.name] = {
            "evidence": dist_evidence,
            "severity": self.dist_signal.severity(dist_evidence),
        }

        out_evidence = self.output_signal.compute(context)
        results[self.output_signal.name] = {
            "evidence": out_evidence,
            "severity": self.output_signal.severity(out_evidence),
        }

        return results
