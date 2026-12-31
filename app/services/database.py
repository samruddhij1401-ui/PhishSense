
import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone

from flask import current_app, has_app_context


# Find the main project folder
BASE_DIR = Path(__file__).resolve().parents[2]

# Default database location
DATABASE_DIR = BASE_DIR / "instance"
DATABASE_PATH = DATABASE_DIR / "phishsense.db"


# 1. Connect to the configured database
def get_db_connection():

    if has_app_context():
        database_path = Path(
            current_app.config.get("DATABASE", DATABASE_PATH)
        )
    else:
        database_path = DATABASE_PATH

    # Create the database folder if needed
    database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(database_path)

    # Return rows in dictionary-like format
    connection.row_factory = sqlite3.Row

    return connection


# 2. Create database tables
def init_db():

    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS analysis_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                risk_level TEXT NOT NULL,
                indicators TEXT NOT NULL,
                explanation TEXT NOT NULL,
                message_length INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS quiz_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


# 3. Save an analysis result
def save_analysis(analysis, message_length):

    connection = get_db_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO analysis_history (
                risk_level,
                indicators,
                explanation,
                message_length,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            analysis["risk_level"],
            json.dumps(analysis["indicators"]),
            analysis["explanation"],
            message_length,
            datetime.now(timezone.utc).isoformat(timespec="seconds")
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# 4. Retrieve analysis history
def get_analysis_history():

    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT *
            FROM analysis_history
            ORDER BY id DESC
        """).fetchall()

        history = []

        for row in rows:
            record = dict(row)
            record["indicators"] = json.loads(record["indicators"])
            history.append(record)

        return history

    finally:
        connection.close()


# 5. Save a quiz result
def save_quiz_result(score, total_questions):

    connection = get_db_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO quiz_history (
                score,
                total_questions,
                created_at
            )
            VALUES (?, ?, ?)
        """, (
            score,
            total_questions,
            datetime.now(timezone.utc).isoformat(timespec="seconds")
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


# 6. Retrieve quiz history
def get_quiz_history():

    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT *
            FROM quiz_history
            ORDER BY id DESC
        """).fetchall()

        history = []

        for row in rows:
            history.append(dict(row))

        return history

    finally:
        connection.close()
