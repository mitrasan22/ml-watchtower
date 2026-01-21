CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    model_id TEXT,
    model_type TEXT,
    signals TEXT,
    decision TEXT,
    action TEXT,
    outcome TEXT,
    success INTEGER
);
