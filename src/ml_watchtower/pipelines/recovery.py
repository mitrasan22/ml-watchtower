from typing import Dict, Any

from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.core.actions import ActionExecutor


def run_recovery_pipeline(
    state: WatchtowerState,
    executor: ActionExecutor,
    execution_context: Dict[str, Any],
) -> WatchtowerState:
    """
    Executes recovery actions decided by the agent graph.
    """

    # No action → nothing to execute
    if not state.action:
        state.history.append({
            "pipeline": "recovery",
            "status": "skipped",
            "reason": "no action decided",
        })
        return state

    # Execute action (rollback, retrain, promote, etc.)
    result = executor.execute(
        action=state.action,
        context=execution_context,
    )

    state.action_result = result

    state.history.append({
        "pipeline": "recovery",
        "action": state.action,
        "result": result,
    })

    return state
