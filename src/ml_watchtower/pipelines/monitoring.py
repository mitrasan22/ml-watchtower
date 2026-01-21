from typing import List, Dict, Any

from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.adapters.base_adapter import BaseAdapter
from ml_watchtower.monitoring.base import BaseMonitor
from ml_watchtower.mlops.mlflow_logger import MLflowLogger
from ml_watchtower.signals.normalizer import SignalNormalizer


def run_monitoring_pipeline(
    state: WatchtowerState,
    adapter: BaseAdapter,
    monitors: List[BaseMonitor],
    raw_inputs: Dict[str, Any],
    mlflow_logger: MLflowLogger | None = None,
) -> WatchtowerState:
    """
    Runs monitoring stage and produces signals.
    """

    # Normalize raw system outputs
    context = adapter.build_context(raw_inputs)

    # Compute signals
    for monitor in monitors:
        result = monitor.run(context)
        state.signals.update(result)
        normalizer = SignalNormalizer()
        state.normalized_signals = normalizer.normalize(state.signals)

    # Record pipeline step
    state.history.append({
        "pipeline": "monitoring",
        "signals": state.signals,
    })

    if mlflow_logger:
        mlflow_logger.log_monitoring(
            run_id=state.run_id,
            model_id=state.model_id,
            model_type=state.model_type,
            signals=state.signals,
        )

    return state
