from ml_watchtower.agents.base import BaseAgent
from ml_watchtower.core.state import WatchtowerState


class SafetyAgent(BaseAgent):
    name = "safety_agent"

    def run(self, state: WatchtowerState) -> WatchtowerState:
        """
        Interprets safety-related signals.
        """

        safety_signal = state.signals.get("safety", {})
        severity = safety_signal.get("severity", 0.0)

        assessment = {
            "severity": severity,
            "status": "unsafe" if severity >= 0.8 else "safe",
        }

        state.assessments["safety"] = assessment

        state.history.append({
            "agent": self.name,
            "assessment": assessment,
        })

        return state
