# © 2026 JadeDing395 · https://github.com/JadeDing395/game-ops-skill · See LICENSE
"""Temporary local dashboard with an independent TapTap Play import worker."""
import json
import secrets
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import board
import tap_import


def choose(root, html, channels, focus=False, timeout=1200):
    path = "/" + secrets.token_urlsafe(24)
    state = {"phase":"idle"}
    result = {"selection":None, "synced":False}
    lock = threading.RLock()
    finished = threading.Event()

    def report(phase, message, **extra):
        nonlocal state
        with lock:
            state = dict(phase=phase, message=message, **extra)

    def worker(renew):
        try:
            count = tap_import.run(root, report, renew)
            with lock:
                result.update(selection=channels[0][0], synced=True, published=count)
                report("done", "已同步 %d 款已上线游戏。" % count if count else "账号已核实，当前没有已上线游戏。", count=count)
        except tap_import.Problem as exc:
            report("error", str(exc))
        except Exception:
            report("error", "导入未完成。请检查官方工具、文件权限和网络后重试。")

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def setup(self):
            super().setup()
            self.connection.settimeout(5)

        def reply(self, code, body=b"", kind="text/html"):
            self.send_response(code)
            self.send_header("Content-Type", kind+"; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.end_headers()
            self.wfile.write(body)

        def status(self):
            with lock:
                body = json.dumps(state).encode()
            self.reply(200, body, "application/json")

        def do_GET(self):
            if self.headers.get("Host") != host:
                return self.reply(403)
            if self.path == path:
                return self.reply(200, html.encode("utf-8"))
            if self.path == path + "/status":
                return self.status()
            if self.path == path + "/board" and result["synced"]:
                snapshot = json.loads((root / "state.json").read_text(encoding="utf-8"))
                data = {**snapshot, "channels":channels, "imported":True, "history":{}}
                self.reply(200, board.render_page(data, bridge=True).encode("utf-8"))
                return
            return self.reply(404)

        def do_POST(self):
            if (self.headers.get("Host") != host or self.path != path or
                    self.headers.get("Origin") != origin or self.headers.get_content_type() != "application/json"):
                return self.reply(403)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size < 100:
                    return self.reply(400)
                data = json.loads(self.rfile.read(size))
                index = data["index"]
                if (set(data) - {"index", "renew"} or type(index) is not int or
                        not 0 <= index < len(channels) or type(data.get("renew", False)) is not bool):
                    return self.reply(400)
            except (KeyError, ValueError, TypeError):
                return self.reply(400)
            with lock:
                if index == 0:
                    if state["phase"] in ("idle", "error", "done"):
                        report("working", "正在检查本机授权…")
                        threading.Thread(target=worker, args=(data.get("renew", False),), daemon=True).start()
                    return self.status()
                if focus or state["phase"] not in ("idle","error"):
                    return self.reply(409)
                result["selection"] = channels[index][0]
                self.reply(204)
                finished.set()

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        host = "127.0.0.1:" + str(server.server_port)
        origin = "http://" + host
        url = origin + path + ("#tap" if focus else "")
        deadline = time.monotonic() + timeout
        print(json.dumps({"localUrl":url, "expiresIn":timeout}), flush=True)
        try:
            webbrowser.open(url)
        except (OSError, webbrowser.Error):
            pass
        server.timeout = 0.5
        while not finished.is_set():
            server.handle_request()
            with lock:
                if state["phase"] in ("working", "approval"):
                    deadline = time.monotonic() + timeout
                if time.monotonic() >= deadline:
                    break
    return result
