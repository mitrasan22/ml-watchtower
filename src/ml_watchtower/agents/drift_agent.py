from ml_watchtower.agents.base import BaseAgent
from ml_watchtower.core.state import WatchtowerState


class DriftAgent(BaseAgent):
    name = "drift_agent"

    def run(self, state: WatchtowerState) -> WatchtowerState:
        """
        Interprets data drift signals (tabular, embeddings, vision, RL).
        """

        drift_signals = [
            s for s in state.normalized_signals
            if s["category"] == "data_drift"
        ]

        max_severity = max(
            (s["severity"] for s in drift_signals),
            default=0.0,
        )

        assessment = {
            "signals": drift_signals,
            "max_severity": max_severity,
            "status": "high" if max_severity > 0.7 else "low",
        }

        state.assessments["drift"] = assessment

        state.history.append({
            "agent": self.name,
            "assessment": assessment,
        })

        return state
