import sqlite3
import json
from datetime import datetime
from typing import Dict, Any


class IncidentStore:
    """
    Persistent memory for past incidents.
    """

    def __init__(self, db_path: str = "incidents.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(open("schema.sql").read())
        conn.commit()
        conn.close()

    def log_incident(
        self,
        model_id: str,
        model_type: str,
        signals: Dict[str, Any],
        decision: str,
        action: str,
        outcome: str,
        success: bool,
    ):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO incidents VALUES (NULL, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                datetime.utcnow().isoformat(),
                model_id,
                model_type,
                json.dumps(signals),
                decision,
                action,
                outcome,
                int(success),
            ),
        )
        conn.commit()
        conn.close()
