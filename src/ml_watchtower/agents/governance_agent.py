from ml_watchtower.agents.base import BaseAgent
from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.core.decisions import Decision, Action


class GovernanceAgent(BaseAgent):
    name = "governance_agent"

    def run(self, state: WatchtowerState) -> WatchtowerState:
        drift = state.assessments.get("drift", {})
        quality = state.assessments.get("quality", {})
        safety = state.assessments.get("safety", {})
        cost = state.assessments.get("cost", {})

        # Hard safety rule
        if safety.get("status") == "unsafe":
            state.decision = Decision.ACT
            state.action = Action.ROLLBACK

        # Severe quality degradation
        elif quality.get("risk_score", 0) > 0.7:
            state.decision = Decision.ACT
            state.action = Action.RETRAIN

        # High drift
        elif drift.get("max_severity", 0) > 0.6:
            state.decision = Decision.INVESTIGATE
            state.action = Action.ALERT

        # Cost anomaly
        elif cost.get("severity", 0) > 0.6:
            state.decision = Decision.ACT
            state.action = Action.THROTTLE

        else:
            state.decision = Decision.MONITOR
            state.action = Action.NO_OP

        state.history.append({
            "agent": self.name,
            "decision": state.decision,
            "action": state.action,
        })

        return state
