
import sqlite3

DB_NAME = "attendance.db"


# 1. Get all Pending Records
def get_pending_records():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM attendance
        WHERE sync_status = 'Pending'
    """)

    records = cursor.fetchall()

    conn.close()

    return records


# 2. Update Pending to Synced
def mark_as_synced(record_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE attendance
        SET sync_status = 'Synced'
        WHERE id = ? AND sync_status = 'Pending'
    """, (record_id,))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    if updated:
        print(f"Record {record_id} marked as Synced!")
        return True

    print(f"Record {record_id} not found or already Synced.")
    return False


# 3. Display Pending Queue
def display_pending_queue():

    records = get_pending_records()

    print("\n========== PENDING QUEUE ==========")

    if not records:
        print("No pending records.")

    for record in records:
        print("ID:", record[0])
        print("Student ID:", record[1])
        print("Course:", record[2])
        print("Date:", record[3])
        print("Attendance:", record[4])
        print("Sync Status:", record[5])
        print("----------------------------------")


# Testing
if __name__ == "__main__":

    display_pending_queue()
