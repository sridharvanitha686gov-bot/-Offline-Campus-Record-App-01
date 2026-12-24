import sqlite3
from contextlib import contextmanager

from . import config


@contextmanager
def connection():
    db = sqlite3.connect(config.DATABASE)
    db.row_factory = sqlite3.Row
    try:
        with db:
            yield db
    finally:
        db.close()


def initialize():
    config.DATABASE.parent.mkdir(parents=True, exist_ok=True)
    with connection() as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS attendance (
                id TEXT PRIMARY KEY NOT NULL,
                student_id TEXT NOT NULL,
                student_name TEXT NOT NULL,
                course TEXT NOT NULL,
                date TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('Present','Absent','Late')),
                sync_status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK(sync_status IN ('Pending','Synced')),
                revision INTEGER NOT NULL DEFAULT 1 CHECK(revision > 0),
                deleted INTEGER NOT NULL DEFAULT 0 CHECK(deleted IN (0,1)),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE UNIQUE INDEX IF NOT EXISTS active_attendance
                ON attendance(student_id COLLATE NOCASE, course COLLATE NOCASE, date)
                WHERE deleted=0;
            CREATE INDEX IF NOT EXISTS pending_attendance ON attendance(sync_status);
        """)
