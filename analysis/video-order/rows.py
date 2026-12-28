"""F8 of CHECKS.txt: the row test of checks/original-series/season_rows.py with 1,000 copies instead of 60 or 200, for the seasons near its mark.
From the project folder:  PYTHON -B analysis/video-order/rows.py FOLDER OLD|NEW      (FOLDER from copies.py)"""
import sys

import numpy as np

sys.path.insert(0, "checks/original-series")
from season_rows import dips, in_random_pieces, read_seasons

seasons = read_seasons(f"{sys.argv[1]}/{sys.argv[2]}/analysis/videos.csv")
for name in ("9", "15", "4", "5", "7b", "16", "17"):
    distances, depth = dips(seasons[name])
    top = np.argsort(-depth)[:3]
    line = f"{sys.argv[2]} season {name:>2}: " + ", ".join(f"{distances[i]} ({depth[i]:.1f})" for i in top)
    for length, kind in ((1, "shuffled"), (6, "pieces of six")):
        chance = np.random.default_rng(8)
        copies = np.array([dips(in_random_pieces(seasons[name], length, chance))[1].max() for _ in range(1000)])
        line += f"; {kind}: middle {np.median(copies):.1f}, as deep {(copies >= depth.max()).sum()} of 1000"
    print(line, flush=True)
