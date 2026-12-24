
from database import create_database
from attendance_storage import add_attendance, get_all_attendance
from pending_queue import get_pending_records

# Initialize database
create_database()

print("\n===== OFFLINE ATTENDANCE TEST =====")

# Save attendance locally
add_attendance(
    "STU301",
    "AI & DS",
    "2026-12-24",
    "Present"
)

# Display all local records
print("\n--- LOCAL DATABASE RECORDS ---")

for record in get_all_attendance():
    print(record)

# Display pending queue
print("\n--- PENDING QUEUE ---")

for record in get_pending_records():
    print(record)

print("\nOffline storage test completed!")
