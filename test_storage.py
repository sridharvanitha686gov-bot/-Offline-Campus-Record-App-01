
from database import create_database
from attendance_storage import (
    add_attendance,
    get_all_attendance,
    get_pending_records
)

# Create database
create_database()

# Add sample records
add_attendance("STU101", "AI & DS", "2026-12-24", "Present")
add_attendance("STU102", "AI & DS", "2026-12-24", "Absent")

# Display all records
print("\n--- ALL ATTENDANCE RECORDS ---")

for record in get_all_attendance():
    print(record)

# Display pending records
print("\n--- PENDING RECORDS ---")

for record in get_pending_records():
    print(record)
