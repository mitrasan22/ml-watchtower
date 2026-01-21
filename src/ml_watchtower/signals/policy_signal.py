from typing import Dict, Any
import numpy as np
from ml_watchtower.signals.base import BaseSignal


class PolicyEntropySignal(BaseSignal):
    """
    Detects exploration collapse in RL policies.
    """

    name = "policy_entropy"
    description = "Policy entropy collapse or instability"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        action_probs = context["action_probabilities"]

        entropy = -float(np.mean(np.sum(
            action_probs * np.log(np.clip(action_probs, 1e-8, 1)),
            axis=1
        )))

        return {
            "entropy": entropy,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        if evidence["entropy"] < 0.1:
            return 1.0
        return max(0.0, 1 - evidence["entropy"])
