import sqlite3
from contextlib import closing

DB = "queries.db"


def log_query(question: str, status: str, seconds: float):
    with closing(sqlite3.connect(DB)) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS queries "
                   "(at TEXT DEFAULT CURRENT_TIMESTAMP, question TEXT, status TEXT, seconds REAL)")
        db.execute("INSERT INTO queries (question, status, seconds) VALUES (?, ?, ?)",
                   (question, status, round(seconds, 2)))
