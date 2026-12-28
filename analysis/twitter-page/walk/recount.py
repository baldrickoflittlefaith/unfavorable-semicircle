#!/usr/bin/env python3
"""Every count on the page of the Twitter account, from the saved files.   nice python3 -B analysis/twitter-page/walk/recount.py > analysis/twitter-page/walk/recount.txt   (project folder; numpy, Pillow)"""
import csv, datetime as dt, glob, json, re
from pathlib import Path
import numpy as np
from PIL import Image
T = Path("archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter"); time = lambda i: f"{dt.datetime.fromtimestamp(((int(i) >> 22) + 1288834974657) / 1000, dt.timezone.utc):%d %B %Y %H:%M:%S}"
num = lambda d, p: {int(m[1]) for f in (T / d).iterdir() if (m := re.match(p, f.name))}
held = {s: num(f"{s} series", rf"♐{s} (\d+)") for s in ("EL", "RIA", "LEE", "CAB", "MUL", "NIL")}; held["10 April"] = num("April 10 Twitter series", r"♐(\d+)")
held["POINT"] = {int(r["position"]) for r in csv.DictReader(open("transcripts/twitter/point-positions.csv", encoding="utf-8")) if r["position"]}
im = np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")); depth = (im[..., 3] > 0).reshape(-1, 4).any(1)[:30001]
nil = re.sub(r"\s", "", open("transcripts/nil.txt", encoding="utf-8").read()); silent = sum(c == "-" and i not in held["NIL"] for i, c in enumerate(nil))
issued = {"EL": 4891, "RIA": 625, "LEE": 16384, "CAB": 1024, "MUL": 4096, "10 April": 932, "NIL": len(nil), "DEPTH": 30001, "POINT": 5819}
absent = {"CAB": 1024 - len(held["CAB"]), "MUL": 4096 - len(held["MUL"]), "NIL": silent, "DEPTH": int((~depth).sum()), "POINT": 15}
print("1. FIRST ACCOUNT, by series: numbers issued, not known to have been online, held, highest number held"); n = a = h = 0
for s in issued:
    k = int(depth[:6710].sum()) if s == "DEPTH" else len(held[s]); n += issued[s]; a += absent.get(s, 0); h += k; print(f"   {s:9}{issued[s]:7,}{absent.get(s, 0):6,}{k:7,}", max(held[s]) if s in held and s != "10 April" else "")
print(f"   together {n:,} numbers, {a:,} not known online, {n - a:,} at most online, {h:,} held; with 574016 (held), 658427 (not held): {n - a + 2:,} and {h + 1:,}. Lost {n - a + 2 - h - 1:,} at most")
print("   files in the short-clip folders, one frame enough:", sum(len(held[s]) for s in held if s != "POINT"))
print("2. RIA's end and the unnamed clips of 13 March (reddit/threads/4dr4ir.md)")
import os, sys; os.path.exists("sources/web-finds/reddit/threads/4dr4ir.md") or sys.exit("The Reddit thread 4dr4ir is missing. To fetch it: python3 tools/get_threads.py 4dr4ir")
s = open("sources/web-finds/reddit/threads/4dr4ir.md", encoding="utf-8").read(); "709092942649139200" in s or print("   The comment with these six tweets is not in the archived copy of the thread")
for i, t in re.findall(r"\*?(\d{18})\\?\|[^|]*\|(♐?[A-Z]* ?\d+)", s): print("  ", t, time(i))
print("3. The start of LEE again on 19 March: garbled tweet", time(711024340754669568), "; LEE 217 at 05:22:16 less 217 x 39.6 s =", (dt.datetime(2016, 3, 19, 5, 22, 16) - dt.timedelta(seconds=217 * 39.6)).time())
print("4. Count of 14.3K in the screenshot of REDLOC's tweet (14,250 to 14,399), with LEE 10800 below it. EL, RIA, 626697, LEE 0 to 10800 and REDLOC would be", x := 4891 + 625 + 1 + 10801 + 1, "; short by", x - 14399, "to", x - 14250, "; unnamed clips of 13 March would add to this")
all_ = 89039 + 5804; print("5. All tweets of the first account:", all_, "= 89,039 on 8 December 2016 + 5,804 of POINT")
print("   less DEPTH's 360 repeats, two texts, 626697 and LEE 0 to 2400 and 1612 to 2400 a second and third time (reported):", all_ - 360 - 3 - 2401 - 789, "different clips")
c = json.load(open(sorted(glob.glob("sources/web-finds/twitter-wayback/*.json"))[0])); j = [json.load(open(f)) for f in glob.glob("sources/web-finds/twitter-wayback/*unfavorablesemi_status*.json")]
print("6. Second account:", len(j), "saved tweets, sources", {x["source"] for x in j}, "; online 6,028 = 16 + 1 + 923 + 4,889 + 198 + 1 =", 16 + 1 + 923 + 4889 + 198 + 1, "; held 25 = 16 + 1 + 1 + 7 copies")
print("7. Time in the numbers: EL 0", time(707060725135646721), "; accounts", time(707046313469333504), time(934524246608502786), time(1110911430835032064))
