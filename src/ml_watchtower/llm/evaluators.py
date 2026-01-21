from typing import Dict, Any
from ml_watchtower.llm.prompts import root_cause_prompt, rollback_reason_prompt


class LLMEvaluator:
    """
    LLM-based advisory evaluator.
    This component does NOT make decisions.
    """

    def __init__(self, llm_client):
        self.llm = llm_client

    def analyze_root_cause(self, signals: Dict[str, Any]) -> str:
        """
        Generate a human-readable root cause explanation.
        """

        summary = "\n".join(
            f"{name}: severity={data.get('severity')}"
            for name, data in signals.items()
        )

        prompt = root_cause_prompt(summary)
        return self.llm.generate(prompt)

    def explain_rollback(
        self,
        decision: str,
        action: str,
        signals: dict,
    ) -> str:
        summary = "\n".join(
            f"{name}: severity={data.get('severity')}"
            for name, data in signals.items()
        )

        context = f"""
            Decision: {decision}
            Action: {action}

            Signals:
            {summary}
            """

        prompt = rollback_reason_prompt(context)
        return self.llm.generate(prompt)