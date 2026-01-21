from typing import Dict, Any

from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.signals.reward_signal import RewardDriftSignal
from ml_watchtower.signals.policy_signal import PolicyEntropySignal
from ml_watchtower.signals.stability_signal import StabilitySignal


class RLMonitor(BaseMonitor):
    """
    Monitoring for online / offline / advanced RL systems.
    """

    def __init__(self):
        self.reward_signal = RewardDriftSignal()
        self.policy_signal = PolicyEntropySignal()
        self.stability_signal = StabilitySignal()

    def run(self, context: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        results = {}

        # Reward dynamics
        reward_evidence = self.reward_signal.compute(context)
        results[self.reward_signal.name] = {
            "evidence": reward_evidence,
            "severity": self.reward_signal.severity(reward_evidence),
        }

        # Policy entropy / exploration
        policy_evidence = self.policy_signal.compute(context)
        results[self.policy_signal.name] = {
            "evidence": policy_evidence,
            "severity": self.policy_signal.severity(policy_evidence),
        }

        # System stability
        stab_evidence = self.stability_signal.compute(context)
        results[self.stability_signal.name] = {
            "evidence": stab_evidence,
            "severity": self.stability_signal.severity(stab_evidence),
        }

        return results
