import mlflow
from typing import Dict, Any


class MLflowLogger:
    """
    Centralized MLflow audit logger.
    Used ONLY by pipelines.
    """

    def __init__(
        self,
        tracking_uri: str | None = None,
        experiment_name: str = "ml-watchtower",
    ):
        if tracking_uri:
            mlflow.set_tracking_uri(tracking_uri)
        mlflow.set_experiment(experiment_name)

    def log_monitoring(
        self,
        run_id: str,
        model_id: str,
        model_type: str,
        signals: Dict[str, Any],
    ):
        with mlflow.start_run(run_name=run_id, nested=True):
            mlflow.log_param("model_id", model_id)
            mlflow.log_param("model_type", model_type)

            for name, payload in signals.items():
                mlflow.log_metric(
                    f"{name}_severity",
                    float(payload.get("severity", 0.0)),
                )

    def log_decision(
        self,
        run_id: str,
        decision: str,
        action: str,
    ):
        with mlflow.start_run(run_name=f"{run_id}_decision", nested=True):
            mlflow.log_param("decision", decision)
            mlflow.log_param("action", action)

    def log_artifacts(
        self,
        run_id: str,
        artifacts: Dict[str, str],
        artifact_path: str = "watchtower",
    ):
        """
        Log artifacts INSIDE an active MLflow run.
        """
        with mlflow.start_run(run_name=f"{run_id}_artifacts", nested=True):
            for _, path in artifacts.items():
                mlflow.log_artifact(path, artifact_path=artifact_path)
