from typing import Dict, Any
import numpy as np
from ml_watchtower.signals.base import BaseSignal


class RewardDriftSignal(BaseSignal):
    """
    Detects degradation in RL reward dynamics.
    """

    name = "reward_drift"
    description = "Change in reward distribution"

    def compute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        rewards = context["episode_rewards"]

        mean_reward = float(np.mean(rewards))
        std_reward = float(np.std(rewards))

        return {
            "mean_reward": mean_reward,
            "std_reward": std_reward,
        }

    def severity(self, evidence: Dict[str, Any]) -> float:
        if evidence["mean_reward"] < 0:
            return 0.9
        return min(1.0, evidence["std_reward"])
