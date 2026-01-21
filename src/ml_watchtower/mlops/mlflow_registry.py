from typing import Dict, Any
import mlflow
from mlflow.tracking import MlflowClient

from ml_watchtower.mlops.registry import ModelRegistry


class MLflowRegistry(ModelRegistry):
    """
    MLflow-backed model registry implementation.
    """

    def __init__(self, tracking_uri: str | None = None):
        if tracking_uri:
            mlflow.set_tracking_uri(tracking_uri)
        self.client = MlflowClient()

    def get_current_model(self, model_id: str) -> Dict[str, Any]:
        """
        Returns the currently promoted (Production) model.
        """
        versions = self.client.get_latest_versions(
            name=model_id,
            stages=["Production"],
        )

        if not versions:
            raise RuntimeError(f"No production model found for {model_id}")

        v = versions[0]
        return {
            "model_id": model_id,
            "version": v.version,
            "run_id": v.run_id,
            "stage": v.current_stage,
        }

    def get_previous_model(self, model_id: str) -> Dict[str, Any]:
        """
        Returns the most recent Staging model (used for rollback).
        """
        versions = self.client.get_latest_versions(
            name=model_id,
            stages=["Staging"],
        )

        if not versions:
            raise RuntimeError(f"No staging model found for {model_id}")

        v = versions[0]
        return {
            "model_id": model_id,
            "version": v.version,
            "run_id": v.run_id,
            "stage": v.current_stage,
        }

    def promote_model(self, model_id: str, version: str) -> Dict[str, Any]:
        """
        Promotes a model version to Production.
        """
        self.client.transition_model_version_stage(
            name=model_id,
            version=version,
            stage="Production",
            archive_existing_versions=True,
        )

        return {
            "model_id": model_id,
            "version": version,
            "stage": "Production",
            "status": "promoted",
        }
