def root_cause_prompt(signal_summary: str) -> str:
    return f"""
You are an AI system assisting with ML monitoring analysis.

Monitoring evidence:
{signal_summary}

Tasks:
1. Identify the most likely root cause.
2. Indicate whether the issue is transient or systemic.
3. Suggest possible mitigations.

Respond concisely using bullet points.
"""


def decision_support_prompt(context: str) -> str:
    return f"""
You are assisting an autonomous AI governance system.

Context:
{context}

Provide a short advisory note.
Do NOT give commands or thresholds.
"""
def rollback_reason_prompt(context: str) -> str:
    return f"""
You are assisting an ML governance system.

A rollback action has already been executed.

Context:
{context}

Explain:
1. Why rollback was appropriate
2. What risks were avoided
3. Whether rollback is likely temporary or permanent

Do NOT suggest new actions.
Respond concisely in bullet points.
"""
