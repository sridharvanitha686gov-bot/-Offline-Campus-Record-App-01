# Campus Record attendance UI

From this directory run `python -m http.server 8164 --bind 127.0.0.1` and visit http://127.0.0.1:8164/ in a browser. Stop with Ctrl+C. No packages or internet connection are required.

- index.html contains the attendance form and records list.
- style.css controls responsive layout, focus indicators and status labels.
- app.js handles form submission, feedback, search and filtering.
- attendance-service.js is the temporary localStorage adapter.

Use test data only. Entries persist in this browser profile for this origin until site data is cleared. They stay Pending. There is no SQLite access or synchronization.

For FastAPI integration replace the adapter methods. list() resolves to an array of records, newest first. add({student, date, status}) resolves to the created record. Each record includes student (string), date (YYYY-MM-DD), status (Present or Absent) and sync (Pending or Synced). Map API fields in the adapter and reject failed requests. Update the preview notice and storage messages when connecting the API.

## Sample data and dashboard

Six sample entries appear alongside saved entries. The sample dates represent today and yesterday. Uncheck Show sample records to view only your own browser records. Samples reappear on a fresh visit and are never stored with your entries. Synced is simulated. Dashboard totals reflect all included records before search and attendance or sync filters.
Records also support optional group (class or section), subject and notes strings. Search includes all three. Older entries without these fields remain compatible.
