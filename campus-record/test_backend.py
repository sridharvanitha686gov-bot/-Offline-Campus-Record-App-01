import json
import socket
import tempfile
import threading
import time
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from uuid import UUID

import uvicorn

from backend import config, database
from backend.main import app


@contextmanager
def running():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        server = uvicorn.Server(uvicorn.Config(app, log_level="error"))
        thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        thread.start()
        try:
            for _ in range(500):
                if server.started:
                    break
                time.sleep(.01)
            else:
                raise RuntimeError("Server failed to start")
            yield "http://127.0.0.1:" + str(sock.getsockname()[1])
        finally:
            server.should_exit = True
            thread.join(5)


class BackendTests(unittest.TestCase):
    def call(self, method, path, code=200, body=None):
        request = Request(self.base + path, method=method,
                          data=json.dumps(body).encode() if body else None,
                          headers={"Content-Type": "application/json"})
        try:
            result = urlopen(request, timeout=5)
        except HTTPError as error:
            result = error
        with result:
            self.assertEqual(result.status, code)
            return json.load(result)

    def test_lifecycle(self):
        path = "/api/attendance"
        data = dict(student_id=" STU1 ", student_name="Test Student", course="Math",
                    date="2026-12-24", status="Present")
        with tempfile.TemporaryDirectory() as tmp, patch.object(
            config, "DATABASE", Path(tmp) / "data" / "test.db"
        ):
            with running() as self.base:
                self.assertEqual(self.call("GET", path), [])
                for invalid in (dict(student_id=" "), dict(student_name=""), dict(course=" "),
                                dict(status="Unknown"), dict(date="2026-02-30"),
                                dict(sync_status="Synced"), dict(deleted=True)):
                    self.call("POST", path, 422, data | invalid)
                row = self.call("POST", path, 201, data)
                self.assertEqual(UUID(row["id"]).version, 4)
                self.assertEqual(row["sync_status"], "Pending")
                self.call("POST", path, 409, data | dict(course="math"))
                url = path + "/" + row["id"]
                self.call("PUT", url, 422, data | dict(sync_status="Synced"))
                edited = self.call("PUT", url, 200, data | dict(status="Late"))
                self.assertEqual(edited["revision"], 2)
                self.assertEqual(edited["sync_status"], "Pending")
                self.call("POST", "/api/sync", 503)
            with running() as self.base:
                self.assertEqual(self.call("GET", path), [edited])
                removed = self.call("DELETE", url)
                self.assertTrue(removed["deleted"])
                self.assertEqual(removed["revision"], 3)
                self.assertEqual(self.call("GET", path), [])
                self.call("DELETE", url, 404)
                self.call("PUT", url, 404, data)
                self.call("POST", path, 201, data)
                self.call("POST", "/api/sync", 503)
                self.assertEqual(self.call("GET", "/api/status"), dict(
                    online=None, last_synced=None, pending_count=2, sync_configured=False))
                with database.connection() as db:
                    self.assertEqual(db.execute(
                        "SELECT COUNT(*) FROM attendance WHERE sync_status='Pending'"
                    ).fetchone()[0], 2)

