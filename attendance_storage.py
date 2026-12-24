
import sqlite3

DB_NAME = "attendance.db"


# 1. Add Attendance Record with Validation
def add_attendance(student_id, course, date, status):

    student_id = student_id.strip()
    course = course.strip()
    status = status.strip().capitalize()

    allowed_status = ["Present", "Absent", "Late"]

    if not student_id:
        print("Error: Student ID is required!")
        return False

    if not course:
        print("Error: Course is required!")
        return False

    if status not in allowed_status:
        print("Error: Invalid attendance status!")
        return False

    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()

            # Check duplicate attendance
            cursor.execute("""
                SELECT id FROM attendance
                WHERE student_id = ?
                AND course = ?
                AND date = ?
            """, (student_id, course, date))

            if cursor.fetchone():
                print("Duplicate attendance! Record already exists.")
                return False

            cursor.execute("""
                INSERT INTO attendance
                (student_id, course, date, status, sync_status)
                VALUES (?, ?, ?, ?, 'Pending')
            """, (student_id, course, date, status))

        print("Attendance saved locally!")
        return True

    except sqlite3.Error as e:
        print("Database Error:", e)
        return False


# 2. Get All Attendance Records
def get_all_attendance():

    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM attendance")
            records = cursor.fetchall()

            return records

    except sqlite3.Error as e:
        print("Database Error:", e)
        return []


# 3. Get Only Pending Records
def get_pending_records():

    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT * FROM attendance
                WHERE sync_status = 'Pending'
            """)

            records = cursor.fetchall()

            return records

    except sqlite3.Error as e:
        print("Database Error:", e)
        return []


if __name__ == "__main__":

    print("Attendance Storage Module Ready!")

    print("\nAll Attendance:")
    for record in get_all_attendance():
        print(record)

    print("\nPending Attendance:")
    for record in get_pending_records():
        print(record)
