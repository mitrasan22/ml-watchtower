from typing import Dict, Any

from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.signals.output_signal import OutputStabilitySignal
from ml_watchtower.signals.latency_signal import LatencySignal
from ml_watchtower.signals.cost_signal import CostSignal


class LLMMonitor(BaseMonitor):
    """
    Monitoring for LLM inference calls.
    """

    def __init__(self):
        self.output_signal = OutputStabilitySignal()
        self.latency_signal = LatencySignal()
        self.cost_signal = CostSignal()

    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        results = {}

        # Output quality / stability
        out_evidence = self.output_signal.compute(context)
        results[self.output_signal.name] = {
            "evidence": out_evidence,
            "severity": self.output_signal.severity(out_evidence),
        }

        # Latency
        lat_evidence = self.latency_signal.compute(context)
        results[self.latency_signal.name] = {
            "evidence": lat_evidence,
            "severity": self.latency_signal.severity(lat_evidence),
        }

        # Cost
        cost_evidence = self.cost_signal.compute(context)
        results[self.cost_signal.name] = {
            "evidence": cost_evidence,
            "severity": self.cost_signal.severity(cost_evidence),
        }

        return results
