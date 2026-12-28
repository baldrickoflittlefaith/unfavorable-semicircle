#!/usr/bin/env python3
"""Length of every saved CAB and MUL clip. Run from the project folder: python3 -B analysis/twitter-pages/lengths.py > analysis/twitter-pages/lengths.txt"""
import collections, glob, os, subprocess
D = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
for s in ("CAB", "MUL"):
    c = collections.Counter()
    for f in sorted(glob.glob(D + s + " series/*.mp4")):
        c[round(float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")), 1)] += 1
    print(s, sum(c.values()), "clips; length of the picture in seconds: count", dict(sorted(c.items())))
