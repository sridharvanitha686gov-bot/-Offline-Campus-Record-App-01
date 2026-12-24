# Campus Record — Step 3

Run from the campus-record folder using Python 3.11 or newer. On Windows use PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8020
```

After installation the service works offline. Stop with Ctrl+C. FastAPI creates data/attendance.db on startup. Only frontend files are served. Use loopback only. No authentication is configured.

[Dashboard](http://127.0.0.1:8020/) uses the same FastAPI server and SQLite register as the API. Open that URL rather than serving frontend files separately. The older app database and browser preview data are not imported. The browser reports network availability independently of the local backend. Pending totals include hidden deletions. Sync stays disabled until Supabase is connected.

```powershell
$api = 'http://127.0.0.1:8020/api'
$body = @{student_id='STU101';student_name='Demo Student';course='CS / Algorithms';date='2026-12-24';status='Present'}
$row = Invoke-RestMethod "$api/attendance" -Method Post -ContentType application/json -Body ($body | ConvertTo-Json)
Invoke-RestMethod "$api/attendance"
$body.status = 'Late'
Invoke-RestMethod "$api/attendance/$($row.id)" -Method Put -ContentType application/json -Body ($body | ConvertTo-Json)
Invoke-RestMethod "$api/attendance/$($row.id)" -Method Delete
Invoke-RestMethod "$api/status"
```

The example creates a real pending deletion. To test without touching your data run `.\.venv\Scripts\python.exe -m unittest test_backend` instead.

POST creates a UUID and returns 201. PUT replaces the input fields. DELETE hides the record and retains its pending deletion. Revisions increment on edits and deletions. Duplicate active student/class/date keys return 409, invalid input returns 422 and missing records return 404.

GET /api/status counts pending rows including hidden deletions. Internet reachability and last sync are unknown (null). POST /api/sync returns 503 until Supabase is connected. No upload or confirmation is simulated. See [OpenAPI](http://127.0.0.1:8020/openapi.json) for request schemas.
