import mlflow
from mlflow.tracking import MlflowClient


class ModelRegistry:
    """
    MLflow-backed model registry.
    """

    def __init__(self):
        self.client = MlflowClient()

    def register_model(
        self,
        model_uri: str,
        model_name: str,
    ):
        """
        Register a new model version.
        """
        return mlflow.register_model(
            model_uri=model_uri,
            name=model_name,
        )

    def get_previous_model(self, model_name: str):
        """
        Get the previous Production model version.
        """
        versions = self.client.search_model_versions(
            f"name='{model_name}'"
        )

        prod_versions = [
            v for v in versions if v.current_stage == "Production"
        ]

        if len(prod_versions) < 2:
            raise RuntimeError("No previous Production model found")

        # Sort by version number
        prod_versions.sort(key=lambda v: int(v.version))

        return prod_versions[-2]  # previous one

    def promote_model(
        self,
        model_name: str,
        version: str,
        stage: str = "Production",
    ):
        """
        Promote a model version to a stage.
        """
        self.client.transition_model_version_stage(
            name=model_name,
            version=version,
            stage=stage,
            archive_existing_versions=True,
        )
