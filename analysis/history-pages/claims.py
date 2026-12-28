#!/usr/bin/env python3
"""The claims of the 2022 answers about pace and early pictures, for every season.   python3 -B analysis/history-pages/claims.py
Pace over a whole season, and in the busiest hour of it. Season 10 has a wrong date in it (analysis/README.md), so its whole-season pace means nothing."""
import csv, pathlib
R = [r for r in csv.DictReader(open(pathlib.Path(__file__).resolve().parents[1] / "videos.csv", encoding="utf-8")) if r["time_utc_epoch"]]
print("needed for a million in 25 days:", round(1e6 / 25 / 1440, 1), "a minute")
S = {}
for r in R: S.setdefault((r["series"], r["season"]), []).append(float(r["time_utc_epoch"]))
for k, t in sorted(S.items(), key=lambda x: min(x[1])):
    if len(t) < 20: continue
    t.sort(); m = (t[-1] - t[0]) / 60; j = best = 0
    for i in range(len(t)):
        while t[i] - t[j] > 3600: j += 1
        best = max(best, i - j + 1)
    print(f"{k[0]:10} {k[1]:4} {len(t):6} videos in {m:8.0f} min, {len(t) / m:5.1f} a minute; most in any hour {best}")
