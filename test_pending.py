
from database import create_database
from attendance_storage import add_attendance
from pending_queue import (
    get_pending_records,
    mark_as_synced,
    display_pending_queue
)

# Create database
create_database()

# Add sample attendance
add_attendance(
    "STU201",
    "AI & DS",
    "2026-12-24",
    "Present"
)

# Show pending records
display_pending_queue()

# Get pending records
records = get_pending_records()

# Simulate successful cloud confirmation for testing only
if records:
    record_id = records[0][0]
    mark_as_synced(record_id)

# Show remaining pending records
display_pending_queue()
