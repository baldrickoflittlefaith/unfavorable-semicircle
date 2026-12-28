#!/usr/bin/env python3
"""Posting times hidden in tweet numbers. Usage: timing.py depth.json nil.html > out
A tweet's number holds its time to the millisecond (number >> 22, plus Twitter's epoch), and so does its video's
upload number. Reads the saved DEPTH tweets and the saved NIL table (both from the Wayback Machine)."""
import collections, csv, datetime, json, re, sys
import numpy as np
ms = lambda i: (int(i) >> 22) + 1288834974657
when = lambda t: datetime.datetime.fromtimestamp(t / 1000, datetime.timezone.utc).strftime("%F %T")
depth, nil = sys.argv[1:3]
D = []
for x in json.load(open(depth, encoding="utf-8")):
    m = x["extended_entities"]["media"][0]
    n = re.search(r"(\d+)\s+http", x["text"])
    D.append((int(n[1]) if n else -1, ms(m["id"]), ms(x["id"]), m["video_info"].get("duration_millis"), re.sub("<.*?>", "", x["source"])))
N = []
for v, n, t in re.findall(r"ext_tw_video/(\d+)/.*?</td><td>(\d+)</td>.*?status/(\d+)'", open(nil, encoding="utf-8", errors="replace").read()):
    N.append((int(n), ms(v), ms(t), None, None))
for name, R in (("DEPTH", D), ("NIL", N)):
    n, up, tw = (np.array([r[k] for r in R]) for k in range(3))
    o = np.argsort(tw); n, up, tw = n[o], up[o], tw[o]; gap = np.diff(tw) / 1000; lag = (tw - up) / 1000
    print(f"\n{name}: {len(R)} tweets, {when(tw[0])} to {when(tw[-1])}; app {collections.Counter(r[4] for r in R).most_common(3)}")
    print(" numbers", n.min(), "-", n.max(), "| absent inside range", n.max() - n.min() + 1 - len(set(n)), "| repeated", len(n) - len(set(n)), "| out of order", int((np.diff(n) < 0).sum()))
    print(" seconds between posts: percentiles 1,10,50,90,99:", np.percentile(gap, [1, 10, 50, 90, 99]).round(2), "| over 5 min:", int((gap > 300).sum()))
    print(" seconds from upload to post:", np.percentile(lag, [0, 1, 50, 99, 100]).round(2))
    over = int((up[1:] < tw[:-1]).sum()); print(" uploads begun before the previous post finished (parallel work):", over)
    idle = (up[1:] - tw[:-1]) / 1000; print(" seconds from a post to the next upload:", np.percentile(idle, [1, 10, 50, 90, 99]).round(2))
    e = np.arange(0, 1000, 100); print(" ms-of-second histogram of posts", np.histogram(tw % 1000, 10, (0, 1000))[0])
    big = np.where(gap > 300)[0]; print(" pauses over 5 min (after number, start, minutes):", [(int(n[i]), when(tw[i])[5:16], round(gap[i] / 60, 1)) for i in big[:25]])
    h = np.histogram((tw // 3600000) % 24, 24, (0, 24))[0]; print(" posts by UTC hour", h.tolist())
    if R[0][3]: print(" lengths (ms):", collections.Counter(r[3] for r in R).most_common(12), "distinct", len({r[3] for r in R}))
