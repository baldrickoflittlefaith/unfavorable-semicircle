"""second_check.py: the dots again, without any rule for what a dot is -> results/second_check.txt
For the first 60,000 frames: after taking away each frame's middle brightness, how many pixels change by more than 15 levels from one frame to the next, by place in the group of six?
A picture shown twice changes none; a new picture changes as many at the repeat as elsewhere. Run: nice python -B analysis/frame-rate/second_check.py"""
import csv, glob
import subprocess
import numpy as np
P = {r["name"]: r["path"] for r in csv.DictReader(open("analysis/frame-rate/list.tsv"), delimiter="\t")}; out = open("analysis/frame-rate/results/second_check.txt", "w")
W = "one-offs/port one-offs/run one-offs/cfo one-offs/coef one-offs/node one-offs/gen one-offs/revi".split() + [n for n in P if n.startswith(("other/FMI", "other/SECOND", "other/STRAND"))] + ["one-offs/cullet", "one-offs/stem", "series/locus-0", "series/locus-5", "series/locus-12", "series/moth-0", "series/moth-1", "series/moth-30", "one-offs/golden", "series/broad-0"]
for n in W:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", P[n], "-map", "0:v:0", "-frames:v", "60000", "-fps_mode", "passthrough", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    if len(raw) % 2500: print(n, "is not 50 x 50, left out", file=out); continue
    a = np.frombuffer(raw, np.uint8).reshape(-1, 2500); a = a - np.partition(a, 1250, 1)[:, 1250:1251].astype(np.int16); c = (np.abs(np.diff(a, axis=0)) > 15).sum(1); k = np.arange(1, len(a)) % 6
    t = f"{n:28s} pixels that change, by place 0 to 5: " + " ".join("%5.2f" % c[k == i].mean() for i in range(6)); print(t); print(t, file=out, flush=True)
