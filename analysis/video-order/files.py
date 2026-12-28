"""T20 and T21 of CHECKS.txt: the color files of the seasons are written out in the old or the better order, and two older programs, unchanged, read them.
From the project folder:  PYTHON -B analysis/video-order/files.py FOLDER OLD|NEW text|orders [SEASONS]      (FOLDER from copies.py)"""
import csv
import os
import sys

import numpy as np

folder, name, what = sys.argv[1:4]
source = open({"text": "analysis/colour-text/scan.py", "orders": "analysis/rerun-shapes/t2_orders.py"}[what], encoding="utf-8").read()
seasons = {}
for r in csv.DictReader(open(f"{folder}/{name}/analysis/videos.csv", encoding="utf-8")):
    if r["series"] == "unnamed":
        seasons.setdefault(r["season"], []).append([int(r[c]) for c in "rgb"])
seasons["7a"], seasons["7b"] = seasons["7"][:270], seasons["7"][270:]
if what == "text":
    place = f"{folder}/{name}-clips/viewer/composites/clips"
    os.makedirs(place, exist_ok=True)
    for s, colors in seasons.items():
        np.maximum(colors, 0).astype(np.uint8).tofile(f"{place}/season-{s}.rgb")
    os.chdir(f"{folder}/{name}-clips")
    exec(source)
else:
    lines = source.split("\n")
    first = next(i for i, line in enumerate(lines) if line.startswith("def series"))
    after = next(i for i, line in enumerate(lines) if line.startswith("def speed"))
    last = next(i for i, line in enumerate(lines) if line.startswith("def lay"))
    exec("\n".join(lines[:first] + lines[after:last]))
    for s in (sys.argv[4:] or "1 2 3 6 8 10 11 12 13 14 20 22".split()):
        show("season " + s, np.array(seasons[s], float), np.random.default_rng(int(s)))
