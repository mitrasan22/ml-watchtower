from typing import Dict, Any
from ml_watchtower.core.actions import ActionExecutor
from ml_watchtower.core.decisions import Action
from ml_watchtower.mlops.registry import ModelRegistry


class RollbackExecutor(ActionExecutor):
    """
    Rolls back to the previous stable MLflow model version.
    """

    def __init__(self, registry: ModelRegistry):
        self.registry = registry

    def execute(self, action: str, context: Dict[str, Any]) -> Dict[str, Any]:
        if action != Action.ROLLBACK:
            return {"status": "skipped"}

        model_name = context["model_name"]

        prev = self.registry.get_previous_model(model_name)

        self.registry.promote_model(
            model_name=model_name,
            version=prev.version,
        )

        return {
            "status": "success",
            "rolled_back_to_version": prev.version,
            "stage": "Production",
        }
