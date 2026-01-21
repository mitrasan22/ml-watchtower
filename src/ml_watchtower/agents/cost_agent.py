from ml_watchtower.agents.base import BaseAgent
from ml_watchtower.core.state import WatchtowerState


class CostAgent(BaseAgent):
    name = "cost_agent"

    def run(self, state: WatchtowerState) -> WatchtowerState:
        """
        Interprets cost-related signals.
        """

        cost_signal = state.signals.get("cost", {})
        severity = cost_signal.get("severity", 0.0)

        assessment = {
            "severity": severity,
            "status": "over_budget" if severity > 0.5 else "within_budget",
        }

        state.assessments["cost"] = assessment

        state.history.append({
            "agent": self.name,
            "assessment": assessment,
        })

        return state
