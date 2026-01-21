from ml_watchtower.core.decisions import Decision, Action
from ml_watchtower.core.state import WatchtowerState


def route_after_governance(state: WatchtowerState) -> str:
    """
    Decide whether to end the run or re-enter the loop.
    """

    # If no action or monitoring only, end
    if state.decision in {Decision.IGNORE, Decision.MONITOR}:
        return "end"

    # If action requires validation, re-run monitoring loop
    if state.action in {
        Action.ROLLBACK,
        Action.RETRAIN,
        Action.ADJUST_POLICY,
        Action.THROTTLE,
    }:
        # Mark loop attempt
        state.history.append({
            "loop": "recheck_after_action",
            "action": state.action,
        })
        return "recheck"

    return "end"
