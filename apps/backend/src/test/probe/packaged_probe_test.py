"""Exercise the packaged spike with synthetic data; never print its token."""
import os
import pathlib
import re
import secrets
import sqlite3
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

jar = next(pathlib.Path("build/libs").glob("*-SNAPSHOT.jar"), None)
if jar is None:
    jars = [p for p in pathlib.Path("build/libs").glob("*.jar") if not p.name.endswith("-plain.jar")]
    assert len(jars) == 1, jars
    jar = jars[0]

with tempfile.TemporaryDirectory() as directory:
    database = pathlib.Path(directory) / "test.sqlite"
    token = secrets.token_urlsafe(32)
    env = dict(os.environ, LEETLY_PROBE_TOKEN=token, LEETLY_PROBE_DB_URL=f"jdbc:sqlite:{database}")

    def launch():
        log = tempfile.TemporaryFile(mode="w+")
        process = subprocess.Popen(["java", "-jar", str(jar)], env=env, stdout=log, stderr=subprocess.STDOUT)
        for _ in range(150):
            time.sleep(.1)
            log.seek(0)
            text = log.read()
            match = re.search(r"Tomcat started on port (\d+)", text)
            if match:
                return process, log, int(match.group(1))
            if process.poll() is not None:
                raise AssertionError(f"application exited early: {text}")
        process.terminate()
        raise AssertionError("application did not start")

    def request(port, headers, path="/api/v1/probe", method="GET"):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}{path}", headers=headers, method=method), timeout=2) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as error:
            return error.code, error.read()

    process, log, port = launch()
    try:
        assert request(port, {})[0] == 401
        assert request(port, {"X-Leetly-Probe-Token": "incorrect"})[0] == 401
        assert request(port, {"X-Leetly-Probe-Token": token, "Origin": "https://example.com"})[0] == 401
        assert request(port, {"X-Leetly-Probe-Token": token}) == (200, b"ok")
        assert request(port, {"X-Leetly-Probe-Token": token}, "/other")[0] == 403
        assert request(port, {"X-Leetly-Probe-Token": token}, method="POST")[0] == 403
        log.seek(0)
        assert "Using generated security password" not in log.read()
        with sqlite3.connect(database) as db:
            db.execute("INSERT INTO practice_event VALUES (?, ?, ?, ?, ?)", ("synthetic", "session.started", 1, "2026-01-01T00:00:00Z", "{}"))
    finally:
        process.terminate()
        process.wait(timeout=10)
        log.close()
    process, log, port = launch()
    try:
        assert request(port, {"X-Leetly-Probe-Token": token}) == (200, b"ok")
        with sqlite3.connect(database) as db:
            assert db.execute("SELECT COUNT(*) FROM practice_event WHERE event_id = 'synthetic'").fetchone()[0] == 1
    finally:
        process.terminate()
        process.wait(timeout=10)
        log.close()
print("Packaged probe authentication and SQLite restart passed")
