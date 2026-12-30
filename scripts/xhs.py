# © 2026 JadeDing395 · Game Ops · See LICENSE
"""Only accept the displayed summary or published tool rows, never a page or credentials."""
import copy
import datetime as dt
import json
import math
import re
import sqlite3

import board

FIELDS = set("impressions views cover completion likes comments bookmarks shares gained visits".split())


def dates(start, end, today):
    def parse(value, anchor):
        if not re.fullmatch(r"(?:\d{4}-)?\d{1,2}-\d{1,2}", value):
            raise ValueError("统计日期格式无法确认")
        numbers = [int(part) for part in value.split("-")]
        if len(numbers) == 3:
            return dt.date(*numbers)
        year = anchor.year - (tuple(numbers) > (anchor.month, anchor.day))
        return dt.date(year, *numbers)
    end = parse(end, today)
    start = parse(start, end)
    days = (end - start).days + 1
    if days not in (7, 30) or end > today or (today-end).days > 90:
        raise ValueError("仅支持近期完整的 7 日或 30 日概览")
    return str(days), start.isoformat(), end.isoformat()


def apply(root, data):
    mode, account = data["mode"], data["account"]
    if mode not in ("tools", "social") or not re.fullmatch(r"[\w.-]{2,64}", account, re.ASCII):
        raise ValueError("请核实账号和平台")
    base = "小红书小工具" if mode == "tools" else "小红书"
    lock = sqlite3.connect(root / "lock.sqlite", timeout=4)
    try:
        lock.execute("BEGIN IMMEDIATE")
        state = json.loads((root / "state.json").read_text(encoding="utf-8"))
        sources = state["sources"]
        matches = [k for k,v in sources.items() if k.split("#",1)[0]==base and v.get("account")==account]
        if len(matches)>1:
            raise ValueError("该账号有重复绑定，请先核实")
        key = matches[0] if matches else base+"#"+account
        old = sources.get(key, {})
        now = board.timestamp()
        source = {"account":account,"at":now}
        if mode=="social":
            window, start, end = dates(data["from"], data["to"], dt.date.fromisoformat(now[:10]))
            values = data["values"]
            if (not isinstance(values,dict) or not 2 <= len(values) <= len(FIELDS)
                or set(values)-FIELDS or any(type(v) not in (float,int) or not math.isfinite(v)
                    or abs(v)>1e13 or (k!="gained" and v<0)
                    or (k not in ("completion","cover") and type(v)!=int) for k,v in values.items())):
                raise ValueError("账号统计不完整")
            note = start+" 至 "+end+" · 首页概览"+("（含平台约数）" if data.get("rounded") else "")
            source.update(through=end, note=note, periods={window:values})
        else:
            rows = data["rows"]
            if not isinstance(rows,list) or not 1 <= len(rows) <= 300:
                raise ValueError("没有可核实的已发布作品")
            existing = {r["id"]:r for r in old.get("rows",[])}
            normalized = []
            for item in rows:
                ident,title = item["id"],item["title"].strip()
                if not re.fullmatch(r"[a-zA-Z0-9_-]{6,80}",ident) or not 0<len(title)<=160:
                    raise ValueError("小工具标识或标题无效")
                periods = {}
                if "players" in item:
                    value = item["players"]
                    if type(value)!=int or not 0<=value<=10**12:
                        raise ValueError("累计人数无效")
                    periods["all"]={"players":value}
                prev=existing.get(ident,{})
                prior={k:v for k,v in prev.get("periods",{}).items() if k!="all"}
                note="已发布小工具 · 列表累计，采集于 "+now
                if prior:
                    note+="。其他窗口为旧记录，截至 "+old.get("detailThrough",old.get("through","未知"))
                normalized.append({"id":ident,"title":title,"periods":{**prior,**periods},"note":note})
            if set(existing)-{row["id"] for row in normalized}:
                raise ValueError("可见清单缺少已绑定的小工具，暂不覆盖。请让助手核实分页和发布状态。")
            source.update(rows=normalized, through=now, note="仅列表累计，详细窗口请另行同步")
        if old.get("through","")[:10]>source["through"][:10]:
            raise ValueError("当前数据早于已保存记录")
        previous_day=state["history"].get(key,{}).get(now[:10])
        board.update(state, {"sources":{key:source}}, now)
        if state["sources"][key].get("error"):
            raise ValueError("数据或账号未通过校验，原档案未改变")
        if mode=="tools" and old.get("through"):
            saved=state["sources"][key]
            saved["detailThrough"]=old.get("detailThrough",old["through"])
            if previous_day and previous_day.get("rows") and any("7" in m for m in previous_day["rows"].values()):
                state["history"][key][now[:10]]=previous_day
            else:
                state["history"][key][now[:10]]=copy.deepcopy(state["history"][key][now[:10]])
                for item in state["history"][key][now[:10]]["rows"].values():
                    for period in list(item):
                        if period!="all":
                            del item[period]
        board.write_dashboard(root,state)
        return {"ok":True,"mode":mode,"through":source["through"]}
    finally:
        lock.close()
