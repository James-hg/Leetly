"""Connect the synthetic local pairing server to the packaged Java probe."""
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import tempfile
import threading
import time

from server import PairingServer

root = Path(__file__).resolve().parents[3]
jars = [p for p in (root / 'apps/backend/build/libs').glob('*.jar') if not p.name.endswith('-plain.jar')]
assert len(jars) == 1, 'Build the backend bootJar first'
token = secrets.token_urlsafe(32)
with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryFile(mode='w+') as log:
    env = dict(os.environ, LEETLY_PROBE_TOKEN=token, LEETLY_PROBE_DB_URL=f'jdbc:sqlite:{directory}/probe.sqlite')
    process = subprocess.Popen(['java', '-jar', str(jars[0])], env=env, stdout=log, stderr=subprocess.STDOUT)
    server = None
    try:
        for _ in range(150):
            time.sleep(.1)
            log.seek(0)
            match = re.search(r'Tomcat started on port (\d+)', log.read())
            if match:
                break
            if process.poll() is not None:
                raise AssertionError('Java probe exited before startup')
        else:
            raise AssertionError('Java probe did not start')
        server = PairingServer(int(match.group(1)), token)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        def post(path, payload, cookie=None, csrf=None):
            headers = {'Origin': server.origin, 'Content-Type': 'application/json'}
            if cookie:
                headers['Cookie'] = cookie
            if csrf:
                headers['X-Leetly-CSRF'] = csrf
            connection = http.client.HTTPConnection('127.0.0.1', server.server_port, timeout=3)
            connection.request('POST', path, json.dumps(payload), headers)
            response = connection.getresponse()
            result = response.status, response.read(), response.getheader('Set-Cookie')
            connection.close()
            return result

        status, data, cookie = post('/pair', {'code': server.code})
        assert status == 200
        csrf = json.loads(data)['csrf']
        cookie = cookie.split(';', 1)[0]
        assert post('/probe', {}, cookie, csrf)[:2] == (200, b'ok')
        assert post('/revoke', {}, cookie, csrf)[0] == 200
        assert post('/probe', {}, cookie, csrf)[0] == 403
        print('Synthetic pairing to packaged Java probe and revocation passed')
    finally:
        if server:
            server.shutdown()
            server.server_close()
            thread.join()
        process.terminate()
        process.wait(timeout=10)
