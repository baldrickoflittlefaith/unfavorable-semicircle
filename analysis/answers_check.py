#!/usr/bin/env python3
"""Check three claims in the 2022 ANSWERS post against the first channel's videos.   python3 -I analysis/answers_check.py analysis/videos.csv"""
import csv, sys
R = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["series"] == "unnamed" and r["time_utc_epoch"]]
print("1. 'a million videos in 25 days' needs", round(1e6 / 25 / 1440, 1), "a minute")
for s in range(1, 9):
    t = sorted(float(r["time_utc_epoch"]) for r in R if int(r["season"]) == s)
    if len(t) > 20:
        m = (t[-1] - t[0]) / 60
        print(f"   season {s}: {len(t)} known videos in {m:.0f} min = {len(t) / m:.1f} a minute; a million would take {1e6 / (len(t) / m) / 1440:.0f} days")
two = [r for r in R if r["season"] == "2" and r["r"]]
orange = sum(int(r["r"]) > 200 and int(r["g"]) > 100 and int(r["b"]) < 90 for r in two); dark = sum(int(r["b"]) > int(r["r"]) and int(r["r"]) < 90 for r in two)
print("2. season 2, 'orange/blue pixels':", len(two), "videos,", orange, "orange,", dark, "dark blue,", len(two) - orange - dark, "other")
print("3. season 25, 'small square of multicolored pixels':", [tuple(int(r[c]) for c in "rgb") for r in sorted((r for r in R if r["season"] == "25"), key=lambda r: float(r["time_utc_epoch"]))])
one = [sum(int(r[c]) for c in "rgb") / 3 for r in R if r["season"] == "1" and r["r"]]
print("4. season 1, 'stars in space': share darker than 64 of 255:", round(sum(x < 64 for x in one) / len(one), 2), "brighter than 128:", round(sum(x > 128 for x in one) / len(one), 2))
