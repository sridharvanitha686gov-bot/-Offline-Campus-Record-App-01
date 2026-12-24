
from datetime import date
from attendance_storage import add_attendance


def manual_attendance_entry():

    print("\n===== MANUAL ATTENDANCE ENTRY =====")

    student_id = input("Enter Student ID: ").strip()
    course = input("Enter Course/Class: ").strip()

    print("\nAttendance Options:")
    print("1. Present")
    print("2. Absent")
    print("3. Late")

    choice = input("Select attendance (1-3): ").strip()

    attendance_options = {
        "1": "Present",
        "2": "Absent",
        "3": "Late"
    }

    if not student_id or not course:
        print("Student ID and Course are required!")
        return

    if choice not in attendance_options:
        print("Invalid attendance selection!")
        return

    status = attendance_options[choice]

    attendance_date = date.today().isoformat()

    add_attendance(
        student_id,
        course,
        attendance_date,
        status
    )

    print("\nAttendance Entry Completed!")
    print("Student ID:", student_id)
    print("Course:", course)
    print("Date:", attendance_date)
    print("Status:", status)
    print("Sync Status: Pending")


if __name__ == "__main__":
    manual_attendance_entry()
