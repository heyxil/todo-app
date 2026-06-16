import sqlite3
from pathlib import Path
from dataclasses import dataclass

DB_PATH = Path(__file__).parent / "data" / "todos.db"


@dataclass
class Todo:
    id: int
    title: str
    done: bool


def get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done  INTEGER NOT NULL DEFAULT 0
            )
        """)


def get_all() -> list[Todo]:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM todos ORDER BY id DESC").fetchall()
    return [Todo(r["id"], r["title"], bool(r["done"])) for r in rows]


def create(title: str) -> Todo:
    with get_conn() as conn:
        cur = conn.execute("INSERT INTO todos (title) VALUES (?)", (title,))
        return Todo(cur.lastrowid, title, False)


def toggle(todo_id: int):
    with get_conn() as conn:
        conn.execute("UPDATE todos SET done = NOT done WHERE id = ?", (todo_id,))


def delete(todo_id: int):
    with get_conn() as conn:
        conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
