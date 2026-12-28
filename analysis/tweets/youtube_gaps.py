#!/usr/bin/env python3
"""Do BRILL's missing numbers leave a pause in the upload times? Usage: youtube_gaps.py videos.csv"""
import csv, sys, numpy as np
R = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["series"] == "brill"]
n = np.array([int(r["number"]) for r in R]); t = np.array([int(r["time_utc_epoch"]) for r in R]); o = np.argsort(n); n, t = n[o], t[o]
g, k = np.diff(t), np.diff(n); print(len(n), "videos; out of time order:", int((g < 0).sum()), "; same second:", int((g == 0).sum()))
print("seconds between uploads, percentiles 1,5,10,25,50,75,90,95,99:", np.percentile(g, [1, 5, 10, 25, 50, 75, 90, 95, 99]))
W = 8  # rate over the 8 videos either side, so clumped timestamps average out
def rate(i): return np.median([(t[min(len(t)-1, a+W)] - t[max(0, a-W)]) / (min(len(t)-1, a+W) - max(0, a-W)) for a in (max(0, i-3*W), i-2*W if i > 2*W else 0, min(len(t)-1, i+3*W))])
for j in sorted(set(k)):
    i = np.flatnonzero(k == j); m = np.array([g[a] / max(1, rate(a)) for a in (i if len(i) < 500 else i[::37])]); print(f"skip {j-1}: {len(i)} times; pause / local average: median {np.median(m):.2f}, 10-90% {np.percentile(m,10):.2f} to {np.percentile(m,90):.2f}")
miss = np.flatnonzero(k == 2); big = g > 2.2 * np.median(g); print("pauses over 2.2x median:", int(big.sum()), "of which at a missing number:", int((big & (k > 1)).sum()))
U = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["series"] == "unnamed"]
for s in ("4", "5", "7", "10", "16", "17"):
    u = np.sort(np.array([int(r["time_utc_epoch"]) for r in U if r["season"] == s])); d = np.diff(u); print("season", s, "interval histogram 0..12s:", np.bincount(np.clip(d, 0, 12)).tolist(), "median", np.median(d))
print("BRILL interval histogram 0..12s:", np.bincount(np.clip(g[g >= 0], 0, 12)).tolist())
