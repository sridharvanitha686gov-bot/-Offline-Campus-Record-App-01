import sqlite3
from uuid import uuid4

from ..database import connection
from ..schemas import AttendanceInput


class DuplicateRecord(Exception):
    pass


class MissingRecord(Exception):
    pass


def list_records():
    with connection() as db:
        return [dict(row) for row in db.execute(
            "SELECT * FROM attendance WHERE deleted=0 ORDER BY rowid DESC"
        )]


def read(db, key):
    row = db.execute("SELECT * FROM attendance WHERE id=?", (key,)).fetchone()
    if row is None:
        raise MissingRecord
    return dict(row)


def save(data: AttendanceInput, record_id=None):
    key = str(record_id or uuid4())
    params = dict(data.model_dump(), id=key)
    with connection() as db:
        try:
            if record_id is None:
                db.execute("""
                    INSERT INTO attendance(id,student_id,student_name,course,date,status)
                    VALUES (:id,:student_id,:student_name,:course,:date,:status)
                """, params)
            else:
                changed = db.execute("""
                    UPDATE attendance SET student_id=:student_id, student_name=:student_name,
                        course=:course, date=:date, status=:status, sync_status='Pending',
                        revision=revision+1, updated_at=CURRENT_TIMESTAMP
                    WHERE id=:id AND deleted=0
                """, params)
                if not changed.rowcount:
                    raise MissingRecord
        except sqlite3.IntegrityError as exc:
            if exc.sqlite_errorname == "SQLITE_CONSTRAINT_UNIQUE":
                raise DuplicateRecord from exc
            raise
        return read(db, key)


def delete(record_id):
    key = str(record_id)
    with connection() as db:
        changed = db.execute("""
            UPDATE attendance SET deleted=1, sync_status='Pending',
                revision=revision+1, updated_at=CURRENT_TIMESTAMP
            WHERE id=? AND deleted=0
        """, (key,))
        if not changed.rowcount:
            raise MissingRecord
        return read(db, key)
