from ml_watchtower.agents.base import BaseAgent
from ml_watchtower.core.state import WatchtowerState


class QualityAgent(BaseAgent):
    name = "quality_agent"

    def run(self, state: WatchtowerState) -> WatchtowerState:
        """
        Interprets output quality degradation across all model types.
        """

        quality_signals = [
            s for s in state.normalized_signals
            if s["category"] == "quality"
        ]

        risk_score = (
            sum(s["severity"] for s in quality_signals) / len(quality_signals)
            if quality_signals else 0.0
        )

        assessment = {
            "signals": quality_signals,
            "risk_score": risk_score,
            "status": "degraded" if risk_score > 0.6 else "stable",
        }

        state.assessments["quality"] = assessment

        state.history.append({
            "agent": self.name,
            "assessment": assessment,
        })

        return state
