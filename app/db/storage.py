import sqlite3
from typing import List, Dict, Any, Optional, Tuple

from app.config import get_env, DATABASE_PATH_ENV, DEFAULT_DB_PATH


def _db_path() -> str:
    return get_env(DATABASE_PATH_ENV, DEFAULT_DB_PATH)  # type: ignore[arg-type]


def _connect() -> sqlite3.Connection:
    return sqlite3.connect(_db_path(), check_same_thread=False)


def init_db() -> None:
    conn = _connect()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS generations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            genre TEXT,
            theme TEXT,
            tone TEXT,
            content_type TEXT,
            words INTEGER,
            content TEXT
        );
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS trends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            source TEXT,
            item TEXT,
            score REAL
        );
        """
    )
    conn.commit()
    conn.close()


def save_generation(genre: str, theme: str, tone: str, content_type: str, content: str, words: int) -> None:
    conn = _connect()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO generations (genre, theme, tone, content_type, words, content)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (genre, theme, tone, content_type, words, content),
    )
    conn.commit()
    conn.close()


def list_generations(limit: int = 10) -> List[Dict[str, Any]]:
    conn = _connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT created_at, genre, theme, tone, content_type FROM generations ORDER BY id DESC LIMIT ?",
        (limit,),
    )
    rows = cur.fetchall()
    conn.close()
    keys = ["created_at", "genre", "theme", "tone", "content_type"]
    return [dict(zip(keys, row)) for row in rows]


def get_all_generations() -> List[Dict[str, Any]]:
    conn = _connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, created_at, genre, theme, tone, content_type, words, content FROM generations ORDER BY id DESC"
    )
    rows = cur.fetchall()
    conn.close()
    keys = ["id", "created_at", "genre", "theme", "tone", "content_type", "words", "content"]
    return [dict(zip(keys, row)) for row in rows]


def save_trend_snapshot(source: str, items: List[Tuple[str, float]]) -> None:
    conn = _connect()
    cur = conn.cursor()
    cur.executemany(
        "INSERT INTO trends (source, item, score) VALUES (?, ?, ?)",
        [(source, item, float(score)) for item, score in items],
    )
    conn.commit()
    conn.close()
