from typing import Dict, Any
from ml_watchtower.adapters.base_adapter import BaseAdapter


class RLAdapter(BaseAdapter):
    """
    Adapter for reinforcement learning systems.
    """

    def build_context(self, raw_inputs: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "episode_rewards": raw_inputs["episode_rewards"],
            "action_probabilities": raw_inputs["action_probabilities"],
            "crash_count": raw_inputs.get("crash_count", 0),
            "nan_events": raw_inputs.get("nan_events", 0),
        }
