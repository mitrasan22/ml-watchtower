from typing import Dict, Any

from ml_watchtower.core.actions import ActionExecutor
from ml_watchtower.core.decisions import Action


class RetrainExecutor(ActionExecutor):
    """
    Triggers a retraining workflow.
    """

    def execute(self, action: str, context: Dict[str, Any]) -> Dict[str, Any]:
        if action != Action.RETRAIN:
            return {"status": "skipped"}

        return {
            "status": "scheduled",
            "job_id": context.get("job_id", "retrain_job"),
        }
