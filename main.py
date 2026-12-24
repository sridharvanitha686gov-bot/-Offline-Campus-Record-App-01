
from database import create_database, add_attendance

# Create database
create_database()

# Add sample attendance
add_attendance(
    "STU001",
    "AI & DS",
    "2026-12-24",
    "Present"
)

add_attendance(
    "STU002",
    "AI & DS",
    "2026-12-24",
    "Absent"
)

print("Attendance records added!")
