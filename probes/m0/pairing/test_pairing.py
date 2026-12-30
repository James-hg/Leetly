"""Synthetic HTTP tests for the disposable pairing server."""
import http.client
import importlib.util
import json
from pathlib import Path
import threading
import unittest

spec = importlib.util.spec_from_file_location("pairing_server", Path(__file__).with_name("server.py"))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PairingTest(unittest.TestCase):
    def setUp(self):
        self.now = 0
        self.server = module.PairingServer(1, "synthetic", lambda: self.now)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.origin = self.server.origin

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def post(self, path, body, origin=None, cookie=None, csrf=None):
        headers = {"Origin": self.origin if origin is None else origin, "Content-Type": "application/json"}
        if cookie:
            headers["Cookie"] = cookie
        if csrf:
            headers["X-Leetly-CSRF"] = csrf
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port)
        connection.request("POST", path, json.dumps(body), headers)
        response = connection.getresponse()
        status, data, set_cookie = response.status, response.read(), response.getheader("Set-Cookie")
        connection.close()
        return status, data, set_cookie

    def pair(self):
        status, data, cookie = self.post("/pair", {"code": self.server.code})
        self.assertEqual(status, 200)
        self.assertIn("HttpOnly", cookie)
        self.assertIn("SameSite=Strict", cookie)
        return cookie.split(";", 1)[0], json.loads(data)["csrf"]

    def test_replay_origin_csrf_revocation_and_backend_unavailable(self):
        code = self.server.code
        self.assertEqual(self.post('/pair', {'code': code}, origin='https://example.com')[0], 403)
        cookie, csrf = self.pair()
        self.assertEqual(self.post('/pair', {'code': code})[0], 401)
        self.assertEqual(self.post('/probe', {}, cookie=cookie)[0], 403)
        self.assertEqual(self.post('/probe', {}, origin='https://example.com', cookie=cookie, csrf=csrf)[0], 403)
        self.assertEqual(self.post('/probe', {}, cookie=cookie, csrf=csrf)[0], 502)
        self.assertEqual(self.post('/revoke', {}, cookie=cookie, csrf=csrf)[0], 200)
        self.assertEqual(self.post('/probe', {}, cookie=cookie, csrf=csrf)[0], 403)

    def test_expiration_and_restart(self):
        self.now = module.CODE_LIFETIME
        self.assertEqual(self.post('/pair', {'code': self.server.code})[0], 401)
        self.server.code_deadline = self.now + 1
        cookie, csrf = self.pair()
        replacement = module.PairingServer(1, 'synthetic', lambda: self.now)
        try:
            self.assertFalse(replacement.authenticate(cookie.split('=', 1)[1], csrf))
        finally:
            replacement.server_close()
        self.now += module.SESSION_LIFETIME
        self.assertEqual(self.post('/probe', {}, cookie=cookie, csrf=csrf)[0], 403)

    def test_invalid_shapes(self):
        for payload in ({'code': 'é'}, {'code': 42}, {'code': 'x', 'extra': 1}):
            self.assertIn(self.post('/pair', payload)[0], (400, 401))


if __name__ == '__main__':
    unittest.main()
