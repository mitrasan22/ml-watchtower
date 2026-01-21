from typing import Callable

from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.mlops.artifacts import build_governance_artifacts
from ml_watchtower.mlops.mlflow_logger import MLflowLogger
from ml_watchtower.llm.evaluators import LLMEvaluator


def run_evaluation_pipeline(
    state: WatchtowerState,
    graph_runner: Callable,
    llm_evaluator: LLMEvaluator,
    mlflow_logger: MLflowLogger | None = None,
) -> WatchtowerState:
    """
    Runs agentic decision-making and LLM-based explanations.
    """

    result = graph_runner(state)
    final_state = (
        result if isinstance(result, WatchtowerState)
        else WatchtowerState(**result)
    )

    # -----------------------------
    # Root cause explanation (always)
    # -----------------------------
    root_cause = llm_evaluator.analyze_root_cause(final_state.signals)
    final_state.llm_explanation = root_cause

    final_state.history.append({
        "pipeline": "llm_root_cause",
        "explanation": root_cause,
    })

    # -----------------------------
    # Rollback explanation (ONLY if rollback)
    # -----------------------------
    rollback_reason = None
    if final_state.action == "rollback":
        rollback_reason = llm_evaluator.explain_rollback(
            decision=final_state.decision,
            action=final_state.action,
            signals=final_state.signals,
        )

    final_state.rollback_reason = rollback_reason

    final_state.history.append({
        "pipeline": "evaluation",
        "decision": final_state.decision,
        "action": final_state.action,
        "rollback_reason": rollback_reason,
    })

    # -----------------------------
    # Build governance artifacts
    # -----------------------------
    artifact_paths = build_governance_artifacts(final_state)

    if mlflow_logger:
        mlflow_logger.log_decision(
            run_id=final_state.run_id,
            decision=final_state.decision,
            action=final_state.action,
        )

        mlflow_logger.log_artifacts(
            run_id=final_state.run_id,
            artifacts=artifact_paths,
        )

    return final_state
