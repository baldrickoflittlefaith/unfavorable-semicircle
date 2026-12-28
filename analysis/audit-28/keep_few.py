#!/usr/bin/env python3
"""Look for permanent copies of a few new links, and ask the Internet Archive for at most three. Stops at the first refusal.

Run from the project folder: python3 -B analysis/audit-28/keep_few.py
Sends only the public address of each page. Writes what it finds into wiki/links.json, as tools/links.py does.
"""
import json, re, sys, time, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
src = (ROOT / "tools/links.py").read_text().replace("\nmain()\n", "\n")   # its functions, without running it
L = {"__file__": str(ROOT / "tools/links.py"), "__name__": "links"}
exec(compile(src, "links.py", "exec"), L)
store = json.loads(L["STORE"].read_text())
text = "\n".join(f.read_text() for f in (ROOT / "wiki/pages").rglob("*.md"))
new = [u for u, v in store.items() if v["status"] == "ok" and "copy" not in v and not L["NO_COPY"].search(u) and u in text]
new.sort(key=lambda u: ("pastebin" not in u, "MaheshNat" not in u, "reddit" not in u, u))
print(len(new), "links on our pages have never been looked up")
missing = []
for u in new[:12]:
    a = L["archived"](u.replace("//www.reddit.com/", "//old.reddit.com/")) or L["archived"](u)
    print("look up:", a, u, flush=True)
    if a == "?": break
    store[u]["copy"] = a
    if a is None: missing.append(u)
    time.sleep(2)
for u in [] if L["refusal"].is_set() else missing[:3]:
    try:
        with L["get"]("https://web.archive.org/save/" + u.replace("//www.reddit.com/", "//old.reddit.com/"), timeout=120): r = "asked"
    except urllib.error.HTTPError as e: r = f"refused ({e.code})"
    except Exception as e: r = type(e).__name__
    print("save:", r, u, flush=True)
    if r != "asked": break
    store[u]["copy"] = "asked"; time.sleep(15)
now = json.loads(L["STORE"].read_text())
for u in new[:12]:
    if "copy" in store[u]: now[u]["copy"] = store[u]["copy"]
tmp = L["STORE"].with_suffix(".new"); tmp.write_text(json.dumps(dict(sorted(now.items())), indent=1, ensure_ascii=False)); tmp.replace(L["STORE"])
