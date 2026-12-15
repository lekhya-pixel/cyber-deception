
import os
import sqlite3
from datetime import datetime, timezone

# Database file location
DB_PATH = os.path.join(
    os.path.dirname(__file__),
    "data",
    "events.db"
)


# Function 1: Connect to database
def get_connection():

    # Create data folder if it does not exist
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH, timeout=10)

    # Return rows as dictionaries
    conn.row_factory = sqlite3.Row

    return conn


# Function 2: Create database table
def init_db():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                timestamp TEXT NOT NULL,

                event_type TEXT NOT NULL,

                source_ip TEXT NOT NULL,

                username TEXT,

                path TEXT,

                details TEXT

            )
        """)

        conn.commit()


# Function 3: Insert an event
def record_event(
    event_type,
    source_ip,
    username="",
    path="",
    details=""
):

    timestamp = datetime.now(
        timezone.utc
    ).isoformat(timespec="seconds")

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO events
            (
                timestamp,
                event_type,
                source_ip,
                username,
                path,
                details
            )

            VALUES (?, ?, ?, ?, ?, ?)

        """, (
            timestamp,
            event_type,
            source_ip,
            username,
            path,
            details
        ))

        conn.commit()


# Function 4: Retrieve stored events
def fetch_events(limit=500):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT *
            FROM events
            ORDER BY id DESC
            LIMIT ?
        """, (int(limit),)).fetchall()

    return [dict(row) for row in rows]


# Function 5: Count recent login attempts
def fetch_recent_login_counts(window_minutes=10):

    from datetime import timedelta

    threshold = (
        datetime.now(timezone.utc)
        - timedelta(minutes=window_minutes)
    ).isoformat(timespec="seconds")

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT source_ip, COUNT(*) AS attempts

            FROM events

            WHERE event_type = 'login_attempt'
            AND timestamp >= ?

            GROUP BY source_ip

        """, (threshold,)).fetchall()

    return [dict(row) for row in rows]
