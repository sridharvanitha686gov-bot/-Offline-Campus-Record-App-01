
from attendance_storage import (
    add_attendance,
    get_all_attendance,
    get_pending_records
)

print("\n===== DATABASE FINAL TEST =====")

# Test 1: Add attendance
result = add_attendance(
    "FINAL001",
    "AI & DS",
    "2026-12-24",
    "Present"
)

print("\nInsert Result:", result)

# Test 2: View all records
print("\n===== ALL RECORDS =====")

for record in get_all_attendance():
    print(record)

# Test 3: View pending records
print("\n===== PENDING QUEUE =====")

for record in get_pending_records():
    print(record)

# Test 4: Duplicate test
print("\n===== DUPLICATE TEST =====")

add_attendance(
    "FINAL001",
    "AI & DS",
    "2026-12-24",
    "Absent"
)
