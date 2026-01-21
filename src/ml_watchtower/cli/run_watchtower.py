import argparse
from typing import List

from ml_watchtower.core.state import WatchtowerState
from ml_watchtower.graph.graph_builder import build_watchtower_graph
from ml_watchtower.pipelines.monitoring import run_monitoring_pipeline
from ml_watchtower.pipelines.evaluation import run_evaluation_pipeline


def main():
    parser = argparse.ArgumentParser(
        description="Run ml-watchtower monitoring and governance cycle"
    )

    parser.add_argument("--run-id", required=True)
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--model-type", required=True)

    args = parser.parse_args()

    # --- Initialize state ---
    state = WatchtowerState(
        run_id=args.run_id,
        model_id=args.model_id,
        model_type=args.model_type,
    )

    # NOTE:
    # Adapters, monitors, raw_inputs are expected
    # to be constructed by the user environment.
    #
    # This CLI assumes they are injected externally
    # (e.g., via a wrapper script or notebook).

    raise RuntimeError(
        "run_watchtower CLI is a library entrypoint.\n"
        "Construct adapters, monitors, and raw_inputs in your environment\n"
        "and call run_monitoring_pipeline() programmatically."
    )


if __name__ == "__main__":
    main()
