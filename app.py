from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the notes table if it does not already exist."""
    with get_db_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Send a JSON object containing 'text'."}), 400

    note_text = data.get("text")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    note_text = note_text.strip()
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    with get_db_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text, created_at),
        )
        note_id = cursor.lastrowid

    return jsonify(
        {"id": note_id, "text": note_text, "created_at": created_at}
    ), 201


@app.get("/notes")
def get_notes():
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    notes = [dict(row) for row in rows]
    return jsonify(notes), 200


# Ensure the database exists before the development server starts.
init_db()

if __name__ == "__main__":
    app.run(debug=True)
