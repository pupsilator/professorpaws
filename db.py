"""
SQLite storage for Professor Paws.
Tables:
  users          - everyone who opened the bot
  profiles       - learning progress per user+direction
  subscriptions  - active/expired subscriptions
  payments       - every payment (unique charge_id)
  events         - analytics
  lesson_progress - completed lessons
"""

import sqlite3
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from contextlib import contextmanager

DB_PATH = Path("data") / "profpaws.db"


def _connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


@contextmanager
def db():
    conn = _connect()
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    with db() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id     INTEGER PRIMARY KEY,
                username    TEXT,
                first_name  TEXT,
                source      TEXT,
                created_at  TEXT,
                last_seen   TEXT
            );

            CREATE TABLE IF NOT EXISTS profiles (
                user_id     INTEGER,
                direction   TEXT,
                xp          INTEGER DEFAULT 0,
                streak      INTEGER DEFAULT 0,
                last_lesson TEXT,
                lessons_done INTEGER DEFAULT 0,
                PRIMARY KEY (user_id, direction)
            );

            CREATE TABLE IF NOT EXISTS subscriptions (
                user_id      INTEGER PRIMARY KEY,
                plan         TEXT,
                direction    TEXT,
                expires_at   TEXT,
                started_at   TEXT,
                is_test      INTEGER DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS payments (
                charge_id    TEXT PRIMARY KEY,
                user_id      INTEGER,
                plan         TEXT,
                stars        INTEGER,
                payload      TEXT,
                created_at   TEXT
            );

            CREATE TABLE IF NOT EXISTS events (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id    INTEGER,
                event      TEXT,
                meta       TEXT,
                created_at TEXT
            );

            CREATE TABLE IF NOT EXISTS lesson_progress (
                user_id     INTEGER,
                direction   TEXT,
                lesson_id   TEXT,
                score       INTEGER,
                total       INTEGER,
                completed_at TEXT,
                PRIMARY KEY (user_id, direction, lesson_id)
            );

            CREATE TABLE IF NOT EXISTS quiz_answers (
                user_id     INTEGER,
                lesson_id   TEXT,
                q_index     INTEGER,
                correct     INTEGER,
                created_at  TEXT,
                PRIMARY KEY (user_id, lesson_id, q_index)
            );

            CREATE INDEX IF NOT EXISTS idx_events_user ON events(user_id);
            CREATE INDEX IF NOT EXISTS idx_events_name ON events(event);
            """
        )


def now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


# ---------- users ----------

def upsert_user(user_id: int, username: str = "", first_name: str = "", source: str | None = None):
    with db() as conn:
        row = conn.execute("SELECT user_id, source FROM users WHERE user_id = ?", (user_id,)).fetchone()
        if row is None:
            conn.execute(
                "INSERT INTO users(user_id, username, first_name, source, created_at, last_seen) VALUES (?,?,?,?,?,?)",
                (user_id, username, first_name, source, now_iso(), now_iso()),
            )
            if source:
                log_event(user_id, "start", {"source": source})
        else:
            conn.execute(
                "UPDATE users SET username=?, first_name=?, last_seen=? WHERE user_id=?",
                (username, first_name, now_iso(), user_id),
            )
            # store source once (first touch)
            if source and not row["source"]:
                conn.execute("UPDATE users SET source=? WHERE user_id=?", (source, user_id))


def get_user_source(user_id: int) -> str:
    with db() as conn:
        row = conn.execute("SELECT source FROM users WHERE user_id=?", (user_id,)).fetchone()
        return row["source"] if row and row["source"] else "direct"


def count_users() -> int:
    with db() as conn:
        return conn.execute("SELECT COUNT(*) c FROM users").fetchone()["c"]


# ---------- profiles ----------

def get_profile(user_id: int, direction: str) -> dict:
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM profiles WHERE user_id=? AND direction=?", (user_id, direction)
        ).fetchone()
        if row is None:
            conn.execute(
                "INSERT INTO profiles(user_id, direction, xp, streak, lessons_done) VALUES (?,?,0,0,0)",
                (user_id, direction),
            )
            return {"user_id": user_id, "direction": direction, "xp": 0, "streak": 0,
                    "last_lesson": None, "lessons_done": 0}
        return dict(row)


def complete_lesson(user_id: int, direction: str, lesson_id: str, score: int, total: int) -> dict:
    """Save lesson result, award XP, update streak."""
    today = datetime.now().date().isoformat()
    profile = get_profile(user_id, direction)
    xp_gain = score * 10

    streak = profile["streak"] or 0
    last = profile["last_lesson"]
    if last:
        last_date = datetime.fromisoformat(last).date()
        delta = (datetime.now().date() - last_date).days
        if delta == 0:
            pass  # same day, streak unchanged
        elif delta == 1:
            streak += 1
        else:
            streak = 1
    else:
        streak = 1

    lessons_done = (profile["lessons_done"] or 0)
    with db() as conn:
        existing = conn.execute(
            "SELECT 1 FROM lesson_progress WHERE user_id=? AND direction=? AND lesson_id=?",
            (user_id, direction, lesson_id),
        ).fetchone()
        if existing is None:
            lessons_done += 1
        conn.execute(
            """INSERT INTO lesson_progress(user_id, direction, lesson_id, score, total, completed_at)
               VALUES (?,?,?,?,?,?)
               ON CONFLICT(user_id, direction, lesson_id)
               DO UPDATE SET score=excluded.score, total=excluded.total, completed_at=excluded.completed_at""",
            (user_id, direction, lesson_id, score, total, now_iso()),
        )
        conn.execute(
            """UPDATE profiles SET xp=xp+?, streak=?, last_lesson=?, lessons_done=?
               WHERE user_id=? AND direction=?""",
            (xp_gain, streak, today, lessons_done, user_id, direction),
        )

    log_event(user_id, "aha", {"direction": direction, "lesson": lesson_id, "score": score, "total": total})
    return {"xp_gain": xp_gain, "xp": (profile["xp"] or 0) + xp_gain, "streak": streak,
            "lessons_done": lessons_done}


def get_completed_lessons(user_id: int, direction: str) -> list[str]:
    with db() as conn:
        rows = conn.execute(
            "SELECT lesson_id FROM lesson_progress WHERE user_id=? AND direction=?",
            (user_id, direction),
        ).fetchall()
        return [r["lesson_id"] for r in rows]


# ---------- quiz (server-side answer checking) ----------

def save_answer(user_id: int, lesson_id: str, q_index: int, correct: bool):
    with db() as conn:
        conn.execute(
            """INSERT INTO quiz_answers(user_id, lesson_id, q_index, correct, created_at)
               VALUES (?,?,?,?,?)
               ON CONFLICT(user_id, lesson_id, q_index)
               DO UPDATE SET correct=excluded.correct, created_at=excluded.created_at""",
            (user_id, lesson_id, q_index, 1 if correct else 0, now_iso()),
        )


def get_quiz_score(user_id: int, lesson_id: str) -> int:
    with db() as conn:
        row = conn.execute(
            "SELECT COUNT(*) c FROM quiz_answers WHERE user_id=? AND lesson_id=? AND correct=1",
            (user_id, lesson_id),
        ).fetchone()
        return row["c"] if row else 0


def reset_quiz(user_id: int, lesson_id: str):
    with db() as conn:
        conn.execute(
            "DELETE FROM quiz_answers WHERE user_id=? AND lesson_id=?", (user_id, lesson_id)
        )


# ---------- subscriptions ----------

def get_subscription(user_id: int) -> dict | None:
    with db() as conn:
        row = conn.execute("SELECT * FROM subscriptions WHERE user_id=?", (user_id,)).fetchone()
        return dict(row) if row else None


def is_subscribed(user_id: int) -> bool:
    sub = get_subscription(user_id)
    if not sub:
        return False
    try:
        return datetime.fromisoformat(sub["expires_at"]) > datetime.now()
    except (ValueError, KeyError):
        return False


def activate_subscription(user_id: int, plan: str, days: int, direction: str = "", is_test: bool = False):
    now = datetime.now()
    current = get_subscription(user_id)
    base = now
    if current and is_subscribed(user_id):
        try:
            existing_expiry = datetime.fromisoformat(current["expires_at"])
            if existing_expiry > base:
                base = existing_expiry
        except (ValueError, KeyError):
            pass
    expiry = base + timedelta(days=days)
    with db() as conn:
        conn.execute(
            """INSERT INTO subscriptions(user_id, plan, direction, expires_at, started_at, is_test)
               VALUES (?,?,?,?,?,?)
               ON CONFLICT(user_id) DO UPDATE SET
                 plan=excluded.plan, direction=excluded.direction, expires_at=excluded.expires_at,
                 started_at=excluded.started_at, is_test=excluded.is_test""",
            (user_id, plan, direction, expiry.isoformat(timespec="seconds"),
             now.isoformat(timespec="seconds"), 1 if is_test else 0),
        )
    return expiry


def days_left(user_id: int) -> int:
    sub = get_subscription(user_id)
    if not sub:
        return 0
    try:
        expiry = datetime.fromisoformat(sub["expires_at"])
        seconds = (expiry - datetime.now()).total_seconds()
        if seconds <= 0:
            return 0
        # round up so a fresh 30-day sub reads as 30, not 29
        return int(-(-seconds // 86400))
    except (ValueError, KeyError):
        return 0


# ---------- payments ----------

def save_payment(charge_id: str, user_id: int, plan: str, stars: int, payload: str) -> bool:
    """Returns True if newly saved, False if duplicate (idempotency)."""
    with db() as conn:
        exists = conn.execute("SELECT 1 FROM payments WHERE charge_id=?", (charge_id,)).fetchone()
        if exists:
            return False
        conn.execute(
            "INSERT INTO payments(charge_id, user_id, plan, stars, payload, created_at) VALUES (?,?,?,?,?,?)",
            (charge_id, user_id, plan, stars, payload, now_iso()),
        )
        return True


def payment_stats() -> dict:
    with db() as conn:
        row = conn.execute("SELECT COUNT(*) c, COALESCE(SUM(stars),0) s FROM payments").fetchone()
        return {"count": row["c"], "stars": row["s"]}


# ---------- events ----------

def log_event(user_id: int, event: str, meta: dict | None = None):
    with db() as conn:
        conn.execute(
            "INSERT INTO events(user_id, event, meta, created_at) VALUES (?,?,?,?)",
            (user_id, event, json.dumps(meta or {}, ensure_ascii=False), now_iso()),
        )


def event_counts() -> dict:
    with db() as conn:
        rows = conn.execute("SELECT event, COUNT(*) c FROM events GROUP BY event").fetchall()
        return {r["event"]: r["c"] for r in rows}


def customers_with_active_sub() -> list[int]:
    with db() as conn:
        rows = conn.execute("SELECT user_id FROM subscriptions WHERE expires_at > ?",
                            (now_iso(),)).fetchall()
        return [r["user_id"] for r in rows]
