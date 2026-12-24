
import sqlite3
from contextlib import closing
from pathlib import Path

DB_NAME = str(Path(__file__).resolve().with_name("attendance.db"))

def create_database():
    with closing(sqlite3.connect(DB_NAME)) as conn, conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                course TEXT NOT NULL,
                date TEXT NOT NULL,
                status TEXT NOT NULL,
                sync_status TEXT DEFAULT 'Pending',
                subject TEXT NOT NULL DEFAULT '',
                notes TEXT NOT NULL DEFAULT ''
            )
        """)

        columns = {row[1] for row in cursor.execute("PRAGMA table_info(attendance)")}
        for column in ("subject", "notes"):
            if column not in columns:
                cursor.execute(
                    f"ALTER TABLE attendance ADD COLUMN {column} TEXT NOT NULL DEFAULT ''"
                )

    print("Database and attendance table created successfully!")


if __name__ == "__main__":
    create_database()

def add_attendance(student_id, course, date, status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attendance
        (student_id, course, date, status, sync_status)
        VALUES (?, ?, ?, ?, ?)
    """, (student_id, course, date, status, "Pending"))

    conn.commit()
    conn.close()

    print("Attendance saved successfully!")
