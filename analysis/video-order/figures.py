"""Three figures that the pages quote, in both orders: color difference in season 17 at its row, the same for a shuffled copy, and the rank of 10 among the distances of season 23.
From the project folder:  PYTHON -B analysis/video-order/figures.py FOLDER > analysis/video-order/figures.txt      (FOLDER from copies.py)"""
import csv
import sys

import numpy as np

for name in ("OLD", "NEW"):
    seasons = {}
    for r in csv.DictReader(open(f"{sys.argv[1]}/{name}/analysis/videos.csv", encoding="utf-8")):
        if r["series"] == "unnamed":
            seasons.setdefault(r["season"], []).append([int(r[c]) for c in "rgb"])
    x = np.array(seasons["17"], float)
    step = lambda x, k: np.abs(x[k:] - x[:-k]).mean()
    mixed = np.random.default_rng(1).permutation(x)
    print(name, "season 17:", ", ".join(f"{k}: {step(x, k):.1f}" for k in (51, 52, 92, 93, 94, 95, 96, 185, 186, 187)), f"; shuffled, 95: {step(mixed, 95):.1f}")
    x = np.array(seasons["23"], float)
    d = {k: step(x, k) for k in range(1, 58)}
    depth = {k: np.median([d[j] for j in range(max(1, k - 7), k + 8) if j != k and j in d]) - d[k] for k in range(3, 51)}
    print(name, "season 23: 10 is number", sorted(depth, key=depth.get, reverse=True).index(10) + 1, "of 48 distances")
