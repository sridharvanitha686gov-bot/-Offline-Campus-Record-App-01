
import sqlite3

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM attendance")

records = cursor.fetchall()

print("\n========== ATTENDANCE RECORDS ==========\n")

for record in records:
    print("ID:", record[0])
    print("Student ID:", record[1])
    print("Course:", record[2])
    print("Date:", record[3])
    print("Attendance:", record[4])
    print("Sync Status:", record[5])
    print("---------------------------------------")

conn.close()
