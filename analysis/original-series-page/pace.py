#!/usr/bin/env python3
"""How fast the videos of the original series were posted: python3 analysis/original-series-page/pace.py

Reads analysis/videos.csv (the time in each file name's record, in whole seconds). A pause of 20 minutes or more ends a run of uploads
and is not counted. Season 26, whose times are not those of the posting, is left out.
"""
import csv, statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
times = defaultdict(list)
for r in csv.DictReader(open(ROOT / "analysis/videos.csv")):
    if r["series"] == "unnamed" and r["season"] != "26":
        times[r["season"]].append(int(r["time_utc_epoch"]))
gaps, by = [], {}
for s, t in times.items():
    t.sort()
    by[s] = [b - a for a, b in zip(t, t[1:]) if b - a < 1200]
    gaps += by[s]
q = st.quantiles(gaps, n=4)
print(f"{sum(map(len, times.values())):,} videos, {len(gaps):,} distances below 20 minutes")
print(f"distance: median {st.median(gaps):g} s, quartiles {q[0]:g} and {q[2]:g} s; {sum(g <= 10 for g in gaps) / len(gaps):.0%} at most 10 s")
print(f"average: {60 * len(gaps) / sum(gaps):.2f} videos a minute")
print("by season, videos a minute:", ", ".join(f"{s}: {60 * len(g) / max(1, sum(g)):.1f}" for s, g in by.items() if g))
