import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

import markdown


def build_governance_artifacts(
    state,
    output_dir: str = ".watchtower_artifacts",
) -> Dict[str, str]:
    """
    Builds governance artifacts (machine + human readable).
    """

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    payload: Dict[str, Any] = {
        "timestamp": datetime.utcnow().isoformat(),
        "run_id": state.run_id,
        "model_id": state.model_id,
        "model_type": state.model_type,
        "signals": state.signals,
        "decision": state.decision,
        "action": state.action,
        "history": state.history,
        "llm_explanation": getattr(state, "llm_explanation", None),
        "rollback_reason": getattr(state, "rollback_reason", None),
    }

    json_path = Path(output_dir) / f"{state.run_id}_governance.json"
    html_path = Path(output_dir) / f"{state.run_id}_governance.html"

    with open(json_path, "w") as f:
        json.dump(payload, f, indent=2)

    with open(html_path, "w") as f:
        f.write(_render_html(payload))

    return {
        "json": str(json_path),
        "html": str(html_path),
    }


def _render_html(payload: Dict[str, Any]) -> str:
    # --- Markdown → HTML conversion ---
    llm_text = payload.get("llm_explanation") or "No explanation available."
    llm_html = markdown.markdown(
        llm_text,
        extensions=["extra", "sane_lists"]
    )

    rollback_text = payload.get("rollback_reason")
    rollback_html = (
        markdown.markdown(rollback_text, extensions=["extra", "sane_lists"])
        if rollback_text else None
    )

    return f"""<!DOCTYPE html>
<html>
<head>
  <title>ml-watchtower Governance Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 40px; }}
    h1 {{ color: #2c3e50; }}
    h2 {{ color: #34495e; }}
    pre {{ background: #f4f4f4; padding: 12px; }}
    .decision {{ font-size: 18px; font-weight: bold; }}
    .llm-explanation ul {{ margin-left: 20px; }}
    .llm-explanation strong {{ color: #2c3e50; }}
    .badge {{
        display: inline-block;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 12px;
        background: #eee;
    }}
  </style>
</head>
<body>

<h1>Governance Report</h1>

<p><b>Run ID:</b> {payload["run_id"]}</p>
<p><b>Model:</b> {payload["model_id"]} ({payload["model_type"]})</p>
<p><b>Timestamp:</b> {payload["timestamp"]}</p>

<h2>Decision</h2>
<p class="decision">
Decision: <span class="badge">{payload["decision"]}</span><br/>
Action: <span class="badge">{payload["action"]}</span>
</p>

<h2>LLM Explanation</h2>
<div class="llm-explanation">
{llm_html}
</div>

{"<h2>Rollback Explanation</h2><div class='llm-explanation'>" + rollback_html + "</div>" if rollback_html else ""}

<h2>Signals</h2>
<pre>{json.dumps(payload["signals"], indent=2)}</pre>

</body>
</html>
"""
