#!/usr/bin/env python3
"""When the 2022 account posted, read from its tweet numbers; and one NIL tweet as a worked example.
python3 -B analysis/history-pages/tweet_times.py      (number >> 22 is milliseconds since Twitter's epoch, 1288834974657)"""
import datetime, pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
ms = lambda i: (int(i) >> 22) + 1288834974657
when = lambda i: datetime.datetime.fromtimestamp(ms(i) / 1000, datetime.timezone.utc)
seen = {}
for f in (R / "sources/web-finds/twitter-wayback").glob("*unfavorablesem_status_*.html"):
    seen.setdefault(re.search(r"status_(\d+)", f.name)[1], []).append(f.name[:14])
ids = sorted(seen, key=int)
for i in ids: print(i, when(i).strftime("%F %T UTC"), "| first saved", min(seen[i]))
print("first to seventh:", when(ids[6]) - when(ids[0]), "| seventh to the answers:", when(ids[7]) - when(ids[6]))
print("account made 2019-03-27 14:28:19 UTC, silent for", (when(ids[0]) - when(1110911430835032064)).days, "days")
print("\nNIL, around the missing 218")
page = (R / "analysis/tweets/nil.html").read_text(errors="replace")
N = {int(n): (v, t) for v, n, t in re.findall(r"ext_tw_video/(\d+)/.*?</td><td>(\d+)</td>.*?status/(\d+)'", page)}
last = None
for n in range(215, 222):
    if n not in N: print(n, "no tweet"); continue
    v, t = N[n]; print(n, "video", v, when(v).strftime("%T.%f")[:-3], "tweet", t, when(t).strftime("%T.%f")[:-3], "" if last is None else f"{(ms(t) - last) / 1000:.1f} s after the last tweet"); last = ms(t)
