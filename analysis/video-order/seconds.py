"""F5 of CHECKS.txt: the ten seasons ordered by the earlier of the file's time and the listed time less 0 to 12 seconds: color step and unevenness of neighboring sounds.
From the project folder:  ST_TMP=EMPTY PYTHON -B analysis/video-order/seconds.py FOLDER > analysis/video-order/seconds.txt      (FOLDER from copies.py)"""
import csv
import sys

import numpy as np

sys.path[:0] = ["analysis/straighten"]
import st

SIGNS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
sound = {r["youtube_id"]: r["char"] for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["series"] == "unnamed"}
code = lambda c: SIGNS.index(c) if len(c) == 1 else 36 if c.startswith("ABC") else -1
seasons = [st.season(s) for s in (2, 3, 4, 5, "7b", 8, 11, 13, 14, 16)]
for back in range(13):
    g, step, n = np.zeros((36, 36)), 0, 0
    for color, time, title in seasons:
        order = np.lexsort((time[:, 1], time[:, 0], np.minimum(time[:, 0], time[:, 1] - back)))
        c = np.array([code(sound[title[i][1]]) for i in order])
        a, b = c[:-1], c[1:]
        ok = (a >= 0) & (a < 36) & (b >= 0) & (b < 36)
        np.add.at(g, (a[ok], b[ok]), 1)
        step += np.abs(np.diff(color[order], axis=0)).mean(1).sum()
        n += len(order) - 1
    e = g.sum(1, keepdims=True) * g.sum(0) / g.sum()
    print(f"less {back:2} s: color step {step / n:.2f}, unevenness of the 36 characters {((g - e) ** 2 / e).sum():.0f} (chance 1225, spread 50)")
