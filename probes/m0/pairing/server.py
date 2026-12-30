#!/usr/bin/env python3
"""Disposable browser pairing experiment. Do not use with real data."""
import argparse
import hmac
import http.client
import json
import secrets
import threading
import time
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

CODE_LIFETIME = 120
SESSION_LIFETIME = 300
MAX_BODY = 1024


class PairingServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, backend_port, backend_token, clock=time.monotonic):
        super().__init__(("127.0.0.1", 0), Handler)
        self.origin = f"http://127.0.0.1:{self.server_port}"
        self.backend_port = backend_port
        self.backend_token = backend_token
        self.clock = clock
        self.lock = threading.Lock()
        self.code = secrets.token_urlsafe(24)
        self.code_deadline = clock() + CODE_LIFETIME
        self.sessions = {}

    def pair(self, code):
        with self.lock:
            if (not isinstance(code, str) or not code.isascii() or self.code is None or
                    self.clock() >= self.code_deadline or not hmac.compare_digest(code, self.code)):
                return None
            self.code = None
            session, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
            self.sessions[session] = (csrf, self.clock() + SESSION_LIFETIME)
            return session, csrf

    def authenticate(self, session, csrf):
        with self.lock:
            entry = self.sessions.get(session)
            if not entry:
                return False
            if self.clock() >= entry[1]:
                del self.sessions[session]
                return False
            return isinstance(csrf, str) and csrf.isascii() and hmac.compare_digest(csrf, entry[0])

    def revoke(self, session):
        with self.lock:
            self.sessions.pop(session, None)


class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(3)

    def log_message(self, *_args):
        pass  # Never log pairing codes, session cookies or credentials.

    def respond(self, status, body=b"", content_type="text/plain; charset=utf-8", cookie=None):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        self.send_header("X-Content-Type-Options", "nosniff")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self.end_headers()
        self.wfile.write(body)

    def valid_host(self):
        return self.headers.get("Host") == urlsplit(self.server.origin).netloc

    def same_origin(self):
        return self.valid_host() and self.headers.get("Origin") == self.server.origin

    def session(self):
        try:
            cookies = SimpleCookie(self.headers.get("Cookie", ""))
            return cookies["leetly_probe"].value if "leetly_probe" in cookies else ""
        except Exception:
            return ""

    def do_GET(self):
        if not self.valid_host() or self.headers.get("Origin") not in (None, self.server.origin):
            return self.respond(HTTPStatus.FORBIDDEN)
        files = {"/": ("index.html", "text/html; charset=utf-8"), "/app.js": ("app.js", "text/javascript; charset=utf-8")}
        if self.path not in files:
            return self.respond(HTTPStatus.NOT_FOUND)
        name, content_type = files[self.path]
        self.respond(HTTPStatus.OK, (Path(__file__).parent / name).read_bytes(), content_type)

    def do_POST(self):
        if not self.same_origin():
            return self.respond(HTTPStatus.FORBIDDEN)
        if self.path not in ("/pair", "/probe", "/revoke"):
            return self.respond(HTTPStatus.NOT_FOUND)
        if self.headers.get("Content-Type") != "application/json" or self.headers.get("Transfer-Encoding"):
            return self.respond(HTTPStatus.BAD_REQUEST)
        try:
            length = int(self.headers.get("Content-Length", "-1"))
            if not 0 <= length <= MAX_BODY:
                raise ValueError()
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError()
        except (ValueError, UnicodeDecodeError):
            return self.respond(HTTPStatus.BAD_REQUEST)
        if self.path == "/pair":
            if set(payload) != {"code"}:
                return self.respond(HTTPStatus.BAD_REQUEST)
            result = self.server.pair(payload["code"])
            if not result:
                return self.respond(HTTPStatus.UNAUTHORIZED)
            session, csrf = result
            cookie = f"leetly_probe={session}; HttpOnly; SameSite=Strict; Path=/; Max-Age={SESSION_LIFETIME}"
            return self.respond(HTTPStatus.OK, json.dumps({"csrf": csrf}).encode(), "application/json", cookie)
        session = self.session()
        if payload or not self.server.authenticate(session, self.headers.get("X-Leetly-CSRF")):
            return self.respond(HTTPStatus.FORBIDDEN)
        if self.path == "/revoke":
            self.server.revoke(session)
            return self.respond(HTTPStatus.OK, b"revoked", cookie="leetly_probe=; HttpOnly; SameSite=Strict; Path=/; Max-Age=0")
        connection = http.client.HTTPConnection("127.0.0.1", self.server.backend_port, timeout=2)
        try:
            connection.request("GET", "/api/v1/probe", headers={"X-Leetly-Probe-Token": self.server.backend_token})
            response = connection.getresponse()
            body = response.read(1025)
            if response.status != 200 or body != b"ok":
                raise OSError("backend unavailable")
        except (OSError, http.client.HTTPException):
            return self.respond(HTTPStatus.BAD_GATEWAY, b"backend unavailable")
        finally:
            connection.close()
        self.respond(HTTPStatus.OK, b"ok")


def main():
    import os
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend-port", type=int, required=True)
    args = parser.parse_args()
    token = os.environ.get("LEETLY_PROBE_TOKEN", "")
    if not 1 <= args.backend_port <= 65535 or not 43 <= len(token) <= 128 or not all(c.isascii() and (c.isalnum() or c in "_-") for c in token):
        parser.error("valid backend port and synthetic LEETLY_PROBE_TOKEN required")
    server = PairingServer(args.backend_port, token)
    print(f"Open {server.origin}/ and enter this single-use code within {CODE_LIFETIME} seconds: {server.code}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
