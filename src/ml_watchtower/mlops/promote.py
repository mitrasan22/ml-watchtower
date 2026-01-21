from typing import Dict, Any

from ml_watchtower.core.actions import ActionExecutor
from ml_watchtower.core.decisions import Action
from ml_watchtower.mlops.registry import ModelRegistry


class PromoteExecutor(ActionExecutor):
    """
    Promotes a given model version to production.
    """

    def __init__(self, registry: ModelRegistry):
        self.registry = registry

    def execute(self, action: str, context: Dict[str, Any]) -> Dict[str, Any]:
        if action != Action.PROMOTE:
            return {"status": "skipped"}

        self.registry.promote_model(
            model_id=context["model_id"],
            version=context["version"],
        )

        return {
            "status": "success",
            "promoted_version": context["version"],
        }
