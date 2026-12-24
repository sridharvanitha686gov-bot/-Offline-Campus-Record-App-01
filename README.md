# Campus Record attendance UI

Install dependencies with `python -m pip install -r requirements.txt`, then run `python -m uvicorn api:app --host 127.0.0.1 --port 8000` from this directory. Visit http://127.0.0.1:8000/ in a browser. Stop with Ctrl+C.

- index.html contains the attendance form and records list.
- style.css controls responsive layout, focus indicators and status labels.
- app.js handles form submission, feedback, search and filtering.
- attendance-service.js sends attendance requests to the local API.

Use test data only. Attendance records are stored in `attendance.db` beside the application files. The API initializes the database and migrates older tables to include subject and notes fields. The page shows the browser-reported network state; this does not verify internet access or synchronize records. Records stay Pending until cloud sync is configured.

The API provides `GET /attendance` and `POST /attendance`. The app uses the same API for listing and saving records; failed requests are shown in the UI. A record with the same student, date, and course (or General when no group is supplied) is rejected as a duplicate.

## Sample data and dashboard

Six sample entries appear alongside saved entries. The sample dates represent today and yesterday. Uncheck Show sample records to view only your own browser records. Samples reappear on a fresh visit and are never stored with your entries. Synced is simulated. Dashboard totals reflect all included records before search and attendance or sync filters.
Records also support optional group (class or section), subject and notes strings. Search includes all three. Older entries without these fields remain compatible.
