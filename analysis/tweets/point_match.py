#!/usr/bin/env python3
"""Line up the saved POINT clips (named by the time they were posted) with the community transcript, and count disagreements.

    python3 -I analysis/tweets/point_match.py transcripts/twitter/point.csv transcripts/point.txt OUT.csv

Finds the assignment of clips to positions, in time order, with the fewest disagreements. Writes: file, position, ours, community.
"""
import csv, re, sys
import numpy as np

rows = sorted(csv.DictReader(open(sys.argv[1], encoding="utf-8")), key=lambda r: r["file"])
rows = [r for r in rows if re.fullmatch(r"\d{12}\.mp4", r["file"])] or rows
text = np.array(list(re.sub(r"\s", "", open(sys.argv[2], encoding="utf-8").read()).upper()))
n, m = len(rows), len(text)
best = np.zeros(m + 1)                      # best[j]: most agreements placing the clips so far in the first j positions
take = np.zeros((n, m + 1), bool)
for i, r in enumerate(rows):
    here = np.full(m + 1, -1e9)
    here[1:] = best[:-1] + (text == r["transcript"])
    new = np.maximum.accumulate(here)
    take[i] = here >= new
    best = new
j, place = m, []
for i in range(n - 1, -1, -1):
    while not take[i, j]:
        j -= 1
    j -= 1
    place.append(j)
place.reverse()
bad = [(r["file"], p, r["transcript"], text[p]) for r, p in zip(rows, place) if text[p] != r["transcript"]]
with open(sys.argv[3], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["file", "position", "ours", "community"])
    w.writerows([r["file"], p, r["transcript"], text[p]] for r, p in zip(rows, place))
print(n, "clips,", n - len(bad), "agree;", sum(b[3] == "-" for b in bad), "fill blanks;", sum(b[3] != "-" for b in bad), "differ")
print(bad[:40])
