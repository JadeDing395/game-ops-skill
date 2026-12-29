# © 2026 JadeDing395 · https://github.com/JadeDing395/game-ops-skill · See LICENSE
"""One-shot loopback channel selector. No credentials or external API traffic."""
import json
import secrets
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer


def choose(html, channels, timeout=300):
    path = "/" + secrets.token_urlsafe(24)
    selection = None

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def setup(self):
            super().setup()
            self.connection.settimeout(4)

        def reply(self, code, body=b""):
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            return self.headers.get("Host") == host and self.path == path

        def do_GET(self):
            if not self.allowed():
                return self.reply(404)
            self.reply(200, html.encode("utf-8"))

        def do_POST(self):
            nonlocal selection
            if (not self.allowed() or self.headers.get("Origin") != origin
                    or self.headers.get_content_type() != "application/json"):
                return self.reply(403)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size < 64:
                    return self.reply(400)
                payload = json.loads(self.rfile.read(size))
                index = payload["index"]
                if (set(payload) != {"index"} or type(index) is not int
                        or not 0 <= index < len(channels)):
                    return self.reply(400)
            except (KeyError, ValueError, TypeError):
                return self.reply(400)
            selection = channels[index][0]
            self.reply(204)

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        host = "127.0.0.1:" + str(server.server_port)
        origin = "http://" + host
        deadline = time.monotonic() + timeout
        print(json.dumps({"localUrl": origin + path, "expiresIn": timeout}), flush=True)
        try:
            webbrowser.open(origin + path)
        except (OSError, webbrowser.Error):
            pass
        while selection is None and time.monotonic() < deadline:
            server.timeout = max(0.01, deadline - time.monotonic())
            server.handle_request()
    return selection
