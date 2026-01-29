"""
Create SQLite database and student_predictions table.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / 'database.db'

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS student_predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gender TEXT,
    math_score REAL,
    reading_score REAL,
    writing_score REAL,
    prediction_result REAL,
    timestamp TEXT
);
"""


def main():
    print(f"Creating database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(CREATE_TABLE_SQL)
    conn.commit()
    conn.close()
    print("Database and table `student_predictions` created (if not existed).")


if __name__ == '__main__':
    main()
