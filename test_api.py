import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import api
import database
from fastapi import HTTPException


class AttendanceDuplicateTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "attendance.db")
        self.old_api_db_name = api.DB_NAME
        self.old_database_db_name = database.DB_NAME
        api.DB_NAME = database.DB_NAME = self.db_path
        database.create_database()
        with closing(sqlite3.connect(self.db_path)) as connection, connection:
            connection.execute(
                """
                INSERT INTO attendance
                    (student_id, course, date, status, sync_status)
                VALUES ('STU-1', 'General', '2026-12-24', 'Present', 'Pending')
                """
            )

    def tearDown(self):
        api.DB_NAME = self.old_api_db_name
        database.DB_NAME = self.old_database_db_name
        self.temp_dir.cleanup()

    def test_existing_duplicate_is_rejected_but_new_date_or_course_is_allowed(self):
        duplicate = api.AttendanceInput(
            student_id="STU-1",
            date="2026-12-24",
            status="Absent",
        )
        with self.assertRaises(HTTPException) as error:
            api.add_attendance(duplicate)
        self.assertEqual(error.exception.status_code, 409)

        same_date_new_course = api.add_attendance(
            api.AttendanceInput(
                student_id="STU-1",
                date="2026-12-24",
                status="Present",
                group="Math",
            )
        )
        new_date_same_course = api.add_attendance(
            api.AttendanceInput(
                student_id="STU-1",
                date="2026-12-25",
                status="Present",
            )
        )

        self.assertEqual(same_date_new_course["course"], "Math")
        self.assertEqual(new_date_same_course["course"], "General")
        self.assertEqual(len(api.list_attendance()), 3)


if __name__ == "__main__":
    unittest.main()
