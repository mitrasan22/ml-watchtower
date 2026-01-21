from dataclasses import dataclass, field
from typing import Dict, Any, List
from datetime import datetime


@dataclass
class WatchtowerState:
    run_id: str
    model_id: str
    model_type: str

    # Raw signals from monitors
    signals: Dict[str, Any] = field(default_factory=dict)
    # Normalized signals
    normalized_signals: List[Dict[str, Any]] = field(default_factory=list)

    # Agent assessments
    assessments: Dict[str, Any] = field(default_factory=dict)

    # Governance outputs
    decision: Any | None = None
    action: Any | None = None
    action_result: Dict[str, Any] | None = None

    # Metadata
    verified: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    history: list = field(default_factory=list)
