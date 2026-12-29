# © 2026 JadeDing395 · https://github.com/JadeDing395/game-ops-skill · See LICENSE
"""TapTap Play device authorization and creator stats. No browser session access."""
import datetime as dt
import json
import os
import shutil
import sqlite3
import subprocess
import time
from urllib.parse import urlsplit
import urllib.request

import board

URL = "https://play.taptap.com/create/taptap-play.mjs"
NAME = "TapTap Play"


class Problem(Exception):
    """Only use messages that are safe to display on the local page."""


def official(url):
    parsed = urlsplit(url)
    return parsed.scheme == "https" and parsed.netloc == "play.taptap.com"


def download(path):
    # Single official HTTPS endpoint. Do not follow redirects to third parties.
    class Direct(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    try:
        curl = shutil.which("curl")
        if curl:
            raw = subprocess.run([curl, "-q", "--fail", "--silent", "--proto", "=https",
                                  "--max-time", "25", "--max-filesize", "10000000", URL],
                                 check=True, capture_output=True, timeout=30).stdout
        else:
            with urllib.request.build_opener(Direct).open(URL, timeout=25) as res:
                raw = res.read(10000001)
        if len(raw) > 10000000 or b"// taptap-play " not in raw[:1024] or b"TapTap Play publishing CLI" not in raw[:1024]:
            raise Problem("官方工具格式已变化，已停止。请检查 TapTap Play 官方下载地址。")
        board.save(path, raw.decode("utf-8"))
    except (OSError, subprocess.SubprocessError, UnicodeError) as e:
        raise Problem("未能从 play.taptap.com 下载官方工具。请检查网络后重试。") from e


class Client:
    def __init__(self, root):
        self.root = root
        self.node = shutil.which("node")
        if not self.node:
            raise Problem("找不到 Node.js。请安装 Node.js 18 或更高版本，再重启连接页。")
        ver = subprocess.run([self.node, "-v"], capture_output=True, timeout=8, text=True)
        if ver.returncode or int(ver.stdout.lstrip("v").split(".")[0]) < 18:
            raise Problem("TapTap Play 需要 Node.js 18 或更高版本。")
        self.config = root / "tap-session.json"
        self.cli = root / "taptap-play.mjs"
        if self.cli.is_symlink() or (root / "tap-session.json").is_symlink():
            raise Problem("请检查个人档案中的工具和授权文件。")
        if not self.cli.exists():
            download(self.cli)

    def __call__(self, *args):
        env = {k:v for k,v in os.environ.items()
               if not k.upper().startswith(("TAPTAP_PLAY_", "XD_GAMES_")) and k.upper() != "NODE_OPTIONS"}
        env["TAPTAP_PLAY_CONFIG"] = str(self.config)
        try:
            proc = subprocess.run([self.node, str(self.cli), *args, "--json"],
                                  cwd=self.root, env=env, capture_output=True, timeout=50)
            result = json.loads(proc.stdout)
        except subprocess.TimeoutExpired as e:
            raise Problem("TapTap Play 响应超时，请检查网络并重试。") from e
        except (OSError, ValueError) as e:
            raise Problem("官方工具未返回有效结果，请核对 Node.js 版本和网络。") from e
        if proc.returncode or result.get("ok") is not True:
            code = result.get("error")
            if code in ("authorization_pending", "auth_required", "invalid_token", "unauthorized", "login_required", "token_expired"):
                raise Problem("工具授权已失效，请重新授权。")
            if code in ("forbidden", "token_op_forbidden"):
                raise Problem("当前账号没有读取作品数据的权限。请核对创作者账号。")
            raise Problem("平台查询未成功，请检查网络或稍后重试。")
        return result


def identity(client):
    who = client("whoami", "--if-signed-in")
    if who.get("signedIn") is False:
        return None
    uid = (who.get("user") or {}).get("id")
    if not uid or type(uid) not in (int, str):
        raise Problem("未能核实创作者 ID，已停止导入。")
    return str(uid)


def authorize(client, report, renew=False, interactive=True):
    uid = None if renew else identity(client)
    if uid:
        return uid
    if not interactive:
        raise Problem("未找到已确认的 TapTap Play 授权，请启动连接页。")
    login = client("login", "--start", "--name", "Game Ops",)
    link = login.get("verifyUrl", "")
    if not official(link) or login.get("status") != "pending":
        raise Problem("没有收到有效的 TapTap Play 官方授权链接。")
    interval = max(3, int(login.get("interval") or 3))
    limit = 600
    expires = login.get("expiresAt")
    if isinstance(expires, str):
        try:
            limit = min(limit, dt.datetime.fromisoformat(expires.replace("Z", "+00:00")).timestamp()-time.time())
        except ValueError:
            pass
    deadline = time.monotonic()+limit
    report("approval", "请在 TapTap Play 确认授权。完成后自动导入，无需返回点击。", url=link)
    while time.monotonic()+interval < deadline:
        time.sleep(interval)
        uid = identity(client)
        if uid:
            return uid
    raise Problem("在有效期内没有收到授权确认。请重新授权，若已批准可先尝试继续导入。")


def collect(client, uid, report):
    report("working", "账号已核实，正在获取已上线游戏…")
    listing = client("list", "--all")
    games = listing["games"]
    if listing.get("more") or listing.get("total") not in (None, len(games)):
        raise Problem("平台作品列表不完整，已保留上次数据。")
    published = {g["id"]:g for g in games if g.get("status") == "live"}
    if not published and games and any(not g.get("status") for g in games):
        raise Problem("无法判断作品的发布状态，已保留原看板。")
    details = {}
    for key,g in published.items():
        url = g.get("url") or ""
        if official(url) and not urlsplit(url).query and not urlsplit(url).fragment:
            details[key] = {"link":url}
    periods = {}
    for d in ("1", "7", "30"):
        report("working", "找到 %d 款已上线游戏，正在读取 %s 天统计…" % (len(published), d))
        result = client("stats", "--days", d, "--limit", "1")
        if result.get("metricsAvailable") is not True:
            raise Problem("已核对账号，但当前授权无法读取游戏统计。")
        rows = {g["id"]:g for g in result["games"] if g.get("status") == "live"}
        if rows.keys() - published.keys():
            raise Problem("统计和作品列表不一致，请确认账号后重新同步。")
        periods[d] = {k:result[k] for k in ("metricsAvailable", "platform", "days", "totals")}
        periods[d]["games"] = list(rows.values())
    if identity(client) != uid:
        raise Problem("读取期间账号发生变化，未写入数据。")
    src = board.tap({"tap":periods, "details":details}, {})
    rows = {r["id"]:r for r in src["rows"]}
    for key,g in published.items():
        if key not in rows:
            rows[key] = dict(id=key, title=g["title"], game=key, periods={}, **details.get(key,{}))
    return {"account": uid, "rows":list(rows.values()), "periods":src["periods"], "complete":True}


def run(root, report, renew=False, interactive=True):
    # Only one device authorization may be pending for this profile.
    with sqlite3.connect(root / "tap-import.sqlite", timeout=0) as guard:
        try:
            guard.execute("BEGIN IMMEDIATE")
        except sqlite3.OperationalError as exc:
            raise Problem("已有一次导入正在运行，请回到先前的连接页。") from exc
        report("working", "正在准备 TapTap Play 官方工具…")
        client = Client(root)
        if renew:
            client.config = root / "tap-reauthorize.json"
            client.config.unlink(missing_ok=True)
        uid = authorize(client, report, renew, interactive)
        def check(state):
            old = state["sources"].get(NAME, {})
            if old.get("account") not in (None, uid):
                raise Problem("授权账号与原档案不一致。请用原账号重新授权，或为新账号创建独立档案。")
        path = root / "state.json"
        check(json.loads(path.read_text(encoding="utf-8")))
        source = collect(client, uid, report)
        with sqlite3.connect(root / "lock.sqlite", timeout=10) as lock:
            lock.execute("BEGIN IMMEDIATE")
            state = json.loads(path.read_text(encoding="utf-8"))
            check(state)
            old = state["sources"].get(NAME, {})
            if old.get("rows") and not source["rows"]:
                raise Problem("本次未读到已上线游戏，已保留之前的作品。请检查当前账号。")
            board.update(state, {"sources": {NAME:source}}, board.timestamp())
            if state["sources"][NAME].get("error"):
                raise Problem("作品数据未通过校验，原看板已保留。")
            board.write_dashboard(root, state)
        if renew:
            os.replace(client.config, root / "tap-session.json")
        return len(source["rows"])
