# © 2026 JadeDing395 · https://github.com/JadeDing395/game-ops-skill · See LICENSE
"""Private dashboard storage and normalization. Run with Python 3.9+."""
import argparse
import datetime as dt
import json
import sqlite3
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CHANNELS = json.loads((ASSETS / "channels.json").read_text(encoding="utf-8"))
GAMES = [c[0] for c in CHANNELS[:14]]
SOCIAL = [c[0] for c in CHANNELS[14:]]
ZONE = dt.timezone(dt.timedelta(hours=8))
METRICS = set("players uses impressions viewers took play mean likes comments bookmarks shares ratings stars positive d1 fails loadP90Ms sharers shareCopies shareOpens sharePlayed followers gained visits clicks views completion cover".split())


def timestamp():
    return dt.datetime.now(ZONE).strftime("%Y-%m-%d %H:%M")


def save(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as out:
        out.write(content)
    os.replace(out.name, path)


def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")


def metrics(data):
    clean = {}
    for key in METRICS:
        value = data.get(key)
        if type(value) in (float, int) and value >= 0:
            if key in ("d1", "positive", "completion", "cover") and value > 1:
                raise ValueError(f"{key} 应为 0 到 1")
            clean[key] = value
    if type(data.get("gained")) is int:
        clean["gained"] = data["gained"]
    if clean.get("players") and "play" in clean:
        clean["mean"] = round(clean["play"] / clean["players"], 1)
    return clean


def link(value):
    if not value:
        return ""
    url = urlsplit(value)
    if url.scheme != "https" or not url.hostname or url.username or url.password or url.query or url.fragment:
        raise ValueError("仅保留无参数的公开 HTTPS 链接")
    return value


def recommend(row, baseline):
    m = row["periods"].get("7", {})
    if not m.get("impressions") or not baseline.get("impressions") or "took" not in m or "took" not in baseline:
        return
    rate = m["took"] / m["impressions"]
    mean = baseline["took"] / baseline["impressions"]
    if m["impressions"] < 100 or rate >= mean:
        return
    row.setdefault("action", "把第一步可操作的目标放在首屏，增加一次短提示。用新玩家试走首轮。")
    row.setdefault("cost","预计 30 分钟")
    row.setdefault("review","证据为同期账号对照，验证难度低")
    row.setdefault("target","对比上线前后各 7 天。上手率提高且人均时长稳定才保留，曝光不足 100 次继续观察。")


def tap(input_data, previous):
    periods = input_data["tap"]
    rows = {}
    totals = {}
    for day in ("1", "7", "30"):
        result = periods[day]
        if not result.get("metricsAvailable") or str(result["days"]) != day or result["platform"] != "all":
            raise ValueError("TapTap Play 未授权或统计窗口不匹配")
        totals[day] = metrics({**result["totals"], "play":result["totals"].get("playSec",result["totals"].get("play"))})
        for game in result["games"]:
            if game["status"] != "live":
                continue
            key = game["id"]
            row = rows.setdefault(key, {"id": key, "title": game["title"], "periods": {}})
            row["periods"][day] = metrics({**game, "play": game.get("playSec", game.get("play"))})
    old = {r["id"] for r in previous.get("rows", [])}
    if old and not old.intersection(rows):
        raise ValueError("TapTap 作品与绑定账号不匹配，请检查账号")
    for key, row in rows.items():
        row.update({k:v for k,v in input_data.get("details", {}).get(key, {}).items()
                    if k in ("link","art","game","hint","comparison","feedback","feedbackSource","feedbackVerified","feedbackAt","feedbackCount","action","target","review","cost","note")})
        row.setdefault("game",key)
        if "7" in row["periods"]:
            row["periods"]["7"].update(metrics(input_data.get("details",{}).get(key,{}).get("metrics",{})))

    return {**input_data, "rows": list(rows.values()), "periods": totals}


def verified(item):
    if item.get("feedbackVerified") is not True:
        return False
    if not all(isinstance(item.get(k), str) and item[k].strip() for k in ("feedback", "feedbackSource", "feedbackAt")):
        return False
    try:
        dt.date.fromisoformat(item["feedbackAt"][:10])
    except ValueError:
        return False
    return True


def normalize(name, source, previous, now):
    base = name.split('#', 1)[0]
    account = source["account"].strip()
    if not account or account != previous.get("account", account):
        raise ValueError("账号与绑定不一致，请使用独立档案")
    if base == GAMES[0] and "tap" in source:
        source = tap(source, previous)
    if base in GAMES and "rows" not in source:
        raise ValueError("需要核实作品清单")
    if base in SOCIAL and not source.get("periods") and not source.get("rows"):
        raise ValueError("缺少账号数据")
    old = {r["id"]: r for r in previous.get("rows", [])}
    rows = []
    for item in source.get("rows", []):
        key = str(item["id"]).strip()
        if not key or key in {r["id"] for r in rows}:
            raise ValueError("作品 ID 缺失或重复")
        row = {k: item[k] for k in ("title", "id", "published", "game", "hint", "comparison", "idea", "action", "cost", "target", "review", "note") if k in item}
        # Feedback is data that can trigger user-facing follow-up. Accept it only with explicit evidence.
        if verified(item):
            row["feedback"] = item["feedback"]
            row["feedbackVerified"] = True
            for field in ("feedbackSource", "feedbackAt", "feedbackCount"):
                if field in item: row[field] = item[field]
        row["id"] = key
        row["link"] = link(item.get("link", old.get(key, {}).get("link")))
        row["periods"] = {d: metrics(m) for d, m in item.get("periods", {}).items()}
        if item.get("art", "").startswith("data:image/webp;base64,"):
            row["art"] = item["art"]
        for field in ("art", "game", "hint", "comparison", "idea", "action", "target", "cost"):
            if field in old.get(key, {}):
                row.setdefault(field, old[key][field])
        if verified(old.get(key, {})) and "feedback" not in item:
            row["feedback"] = old[key]["feedback"]
            row["feedbackVerified"] = True
            for field in ("feedbackSource", "feedbackAt", "feedbackCount"):
                if field in old[key]: row[field] = old[key][field]
        for period, values in old.get(key, {}).get("periods", {}).items():
            if period == "24h":
                row["periods"].setdefault(period, values)
        if base == GAMES[0]:
            recommend(row, source.get("periods", {}).get("7", {}))
        rows.append(row)
    if base in SOCIAL:
        rows.extend(r for k, r in old.items() if k not in {v["id"] for v in rows})
    if previous and not source.get("complete") and old.keys() - {r["id"] for r in rows}:
        raise ValueError("本轮作品清单缺项，请核实后重试")
    captured = source.get("at")
    if captured:
        dt.datetime.strptime(captured, "%Y-%m-%d %H:%M")
        if captured > now or captured < previous.get("at", ""):
            raise ValueError("采集时间晚于当前时间或早于上次同步")
    return {"account": account, "at": captured or now, "through": source.get("through", captured or now),
            "note": source.get("note", ""), "rows": rows,
            "periods": {d: metrics(m) for d, m in source.get("periods", {}).items()}}


def update(state, data, now):
    for name, source in data.get("sources", {}).items():
        base = name.split('#', 1)[0]
        if base not in GAMES + SOCIAL:
            raise ValueError("未知平台")
        old = state["sources"].get(name, {})
        if source.get("error"):
            state["sources"][name] = {**old, "error": source["error"], "attempt": now}
            continue
        try:
            new = normalize(name, source, old, now)
        except (KeyError, ValueError, TypeError) as exc:
            state["sources"][name] = {**old, "error": str(exc), "attempt": now}
            continue
        state["sources"][name] = new
        history = state["history"].setdefault(name, {})
        day = now[:10]
        history[day] = {"at": new["at"], "periods": new["periods"],
                        "rows": {r["id"]: r["periods"] for r in new["rows"]}}
        for date in sorted(history)[:-60]:
            del history[date]
    if "plans" in data:
        state["plans"] = data["plans"]
    if "changes" in data:
        for key, change in data["changes"].items():
            state["changes"][key] = {**state["changes"].get(key, {}), **change}
    state["updated"] = now


def render_page(data, bridge=False):
    template = (ASSETS / "index.html").read_text(encoding="utf-8")
    marker = '<script id="snapshot" type="application/json">'
    if template.count(marker + "</script>") != 1:
        raise ValueError("看板模板缺少数据入口，请更新完整的 Skill")
    if bridge:
        template = template.replace("default-src 'none';", "default-src 'none'; connect-src 'self';")
    return template.replace(marker, marker + encode({**data, "bridge": bridge}), 1)


def write_dashboard(root, state):
    data = {**state, "channels": CHANNELS}
    data["history"] = {k: dict(list(v.items())[-14:]) for k, v in state["history"].items()}
    for source in state["sources"].values():
        for row in source.get("rows", []):
            if not verified(row):
                for k in list(row):
                    if k.startswith("feedback"):
                        row.pop(k)
    html = render_page(data)
    save(root / "state.json", encode(state))
    save(root / "游戏运营看板.html", html)
    return data


def main():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["tap-sync", "connect", "init", "update", "status", "render", "actions"])
    parser.add_argument("--profile", required=True)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--live", action="store_true", help="打开自动更新的本机看板")
    parser.add_argument("--taptap", action="store_true", help="直接打开 TapTap Play 导入页")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", args.profile):
        parser.error("请使用本人的独立档案 ID")
    os.umask(0o077)
    root = Path.home() / ".game-ops" / args.profile
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    if root.is_symlink() or (os.name == "posix" and root.stat().st_mode & 0o077):
        raise PermissionError("个人目录需要仅本人可读写")
    path = root / "state.json"
    page = root / "游戏运营看板.html"
    lock = sqlite3.connect(root / "lock.sqlite", timeout=10)
    lock.execute("BEGIN IMMEDIATE")
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
    elif args.command in ("init", "connect"):
        state = {"sources": {}, "plans": [], "changes": {}, "history": {}, "updated": timestamp()}
    else:
        parser.error("请先初始化个人档案")
    if args.command == "actions":
        items = []
        for platform, source in state["sources"].items():
            for row in source.get("rows",[]):
                if row.get("action"):
                    items.append({"platform":platform,"through":source["through"],
                                  **{k:row.get(k) for k in ("id","title","link","action","target","cost")},
                                  "7":row["periods"].get("7",{})})
        items.sort(key=lambda r:r["7"].get("impressions",0), reverse=True)
        plans = [p for p in state["plans"] if p["when"] >= timestamp()[:10]]
        print(encode({"items":items[:3],"plans":plans[:3],"changes":state["changes"]}))
        return
    if args.command == "update":
        if not args.input:
            parser.error("需要 --input")
        update(state, json.loads(args.input.read_text(encoding="utf-8")), timestamp())

    if args.command in ("init", "render", "update", "connect"):
        data = write_dashboard(root, state)
        if args.input and args.input.parent == root and args.input.name == "incoming.json":
            args.input.unlink()
    lock.close()
    if args.command == "tap-sync":
        import tap_import
        try:
            count = tap_import.run(root, lambda *a, **kw: None, interactive=False)
        except tap_import.Problem as exc:
            parser.error(str(exc))
        print(encode({"page":str(page), "synced":True, "published":count}))
        return
    if args.command == "connect":
        from connect import choose
        result = choose(root, render_page(data, bridge=True), CHANNELS, args.taptap, live=args.live)
        print(encode({"page": str(page), **result}))
        return
    print(encode({"page": str(page), "sources": {k: {f: v.get(f) for f in ("account", "at", "through", "error")} for k,v in state["sources"].items()}}))


if __name__ == "__main__":
    main()
