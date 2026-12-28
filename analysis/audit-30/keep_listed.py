#!/usr/bin/env python3
"""Look for permanent copies of the listed links, and ask the Internet Archive for some of those that have none.

Run from the project folder: python3 -B analysis/audit-30/keep_listed.py [REQUESTS]
Unlike `tools/links.py --keep`, which goes through every link, this takes only addresses that stand in
analysis/audit-28/without-copy.tsv AND match ALLOWED: threads of the public subreddit and three pages of software.
Left out: accounts and their files, commit pages, private share links, two threads of 2026 (1qkzv2i and 1wd9ger), and chat.
Sends only the address of each page. Stops at the first refusal. Writes wiki/links.json as tools/links.py does.
"""
import json, re, sys, time, urllib.error
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
src = (ROOT / "tools/links.py").read_text().replace("\nmain()\n", "\n")   # its functions, without running it
L = {"__file__": str(ROOT / "tools/links.py"), "__name__": "links"}
exec(compile(src, "links.py", "exec"), L)
ALLOWED = re.compile(r"https://www\.reddit\.com/r/UnfavorableSemicircle/comments/(?!1)\w+(/\w*)?/?|https://github\.com/smashub/choco|https://github\.com/audacity/\S+|https://github\.com/libsndfile/\S+")
listed = [l.rstrip("\n").split("\t")[2] for l in open(ROOT / "analysis/audit-28/without-copy.tsv")]
urls = [u for u in listed if ALLOWED.fullmatch(u)]
print(len(listed), "listed,", len(urls), "allowed", flush=True)
store = json.loads(L["STORE"].read_text())

def put(u, copy):
    now = json.loads(L["STORE"].read_text())   # read again, so that nobody else's change is lost
    now[u]["copy"] = copy
    tmp = L["STORE"].with_suffix(".new"); tmp.write_text(json.dumps(dict(sorted(now.items())), indent=1, ensure_ascii=False)); tmp.replace(L["STORE"])

old = lambda u: u.replace("//www.reddit.com/", "//old.reddit.com/")
missing = []
for u in urls:
    if L["refusal"].is_set(): break
    if u not in store: continue
    a = L["archived"](old(u))
    if a is None and old(u) != u: a = L["archived"](u)
    print("look up:", a, u, flush=True)
    if a == "?": continue
    put(u, a)
    if a is None: missing.append(u)
    time.sleep(1)
print(len(missing), "without a copy", flush=True)
for u in [] if L["refusal"].is_set() else missing[:int(sys.argv[1]) if len(sys.argv) > 1 else 0]:
    try:
        with L["get"]("https://web.archive.org/save/" + old(u), timeout=120): r = "asked"
    except urllib.error.HTTPError as e: r = f"refused ({e.code})"
    except Exception as e: r = type(e).__name__
    print("save:", r, u, flush=True)
    if r == "asked": put(u, "asked")
    if r.startswith("refused (4"): break
    time.sleep(15)
