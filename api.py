import sqlite3
from contextlib import closing
from datetime import date as Date
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from database import DB_NAME, create_database


BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Campus Record Attendance API")
create_database()


class AttendanceInput(BaseModel):
    student_id: str
    date: str
    status: Literal["Present", "Absent", "Late"]
    group: str = ""
    subject: str = ""
    notes: str = ""


def serialize_record(row):
    return {
        "id": row["id"],
        "student_id": row["student_id"],
        "course": row["course"],
        "date": row["date"],
        "status": row["status"],
        "sync_status": row["sync_status"],
        "subject": row["subject"],
        "notes": row["notes"],
    }


@app.get("/attendance")
def list_attendance():
    with closing(sqlite3.connect(DB_NAME)) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """
            SELECT id, student_id, course, date, status, sync_status, subject, notes
            FROM attendance
            ORDER BY id DESC
            """
        ).fetchall()

    return [serialize_record(row) for row in rows]


@app.post("/attendance", status_code=201)
def add_attendance(record: AttendanceInput):
    student_id = record.student_id.strip()
    course = record.group.strip() or "General"
    subject = record.subject.strip()
    notes = record.notes.strip()

    if not student_id:
        raise HTTPException(status_code=422, detail="Student name or ID is required")

    try:
        parsed_date = Date.fromisoformat(record.date)
    except ValueError as error:
        raise HTTPException(status_code=422, detail="Date must use YYYY-MM-DD format") from error
    if parsed_date.isoformat() != record.date:
        raise HTTPException(status_code=422, detail="Date must use YYYY-MM-DD format")

    with closing(sqlite3.connect(DB_NAME)) as connection:
        connection.row_factory = sqlite3.Row
        connection.execute("BEGIN IMMEDIATE")
        existing = connection.execute(
            """
            SELECT id FROM attendance
            WHERE student_id = ? AND course = ? AND date = ?
            LIMIT 1
            """,
            (student_id, course, record.date),
        ).fetchone()
        if existing:
            connection.rollback()
            raise HTTPException(
                status_code=409,
                detail="Attendance already exists for this student, date, and course.",
            )

        cursor = connection.execute(
            """
            INSERT INTO attendance
                (student_id, course, date, status, sync_status, subject, notes)
            VALUES (?, ?, ?, ?, 'Pending', ?, ?)
            """,
            (student_id, course, record.date, record.status, subject, notes),
        )
        connection.commit()
        row = connection.execute(
            """
            SELECT id, student_id, course, date, status, sync_status, subject, notes
            FROM attendance
            WHERE id = ?
            """,
            (cursor.lastrowid,),
        ).fetchone()

    return serialize_record(row)


@app.get("/", include_in_schema=False)
def serve_index():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/app.js", include_in_schema=False)
def serve_app_script():
    return FileResponse(BASE_DIR / "app.js")


@app.get("/attendance-service.js", include_in_schema=False)
def serve_attendance_service():
    return FileResponse(BASE_DIR / "attendance-service.js")


@app.get("/style.css", include_in_schema=False)
def serve_stylesheet():
    return FileResponse(BASE_DIR / "style.css")
