import sqlite3
import json
from typing import Dict, Any, Optional


class IncidentRetrieval:
    """
    Retrieves similar past incidents.
    """

    def __init__(self, db_path: str = "incidents.db"):
        self.db_path = db_path

    def find_similar(
        self,
        model_type: str,
        decision: Optional[str] = None,
    ):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = """
            SELECT signals, action, success
            FROM incidents
            WHERE model_type = ?
        """
        params = [model_type]

        if decision:
            query += " AND decision = ?"
            params.append(decision)

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "signals": json.loads(row[0]),
                "action": row[1],
                "success": bool(row[2]),
            }
            for row in rows
        ]
