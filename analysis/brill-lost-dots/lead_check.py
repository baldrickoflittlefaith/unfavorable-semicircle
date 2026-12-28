"""The lead's own check: how many pixels stand out from the background in single BRILL videos. python3 -B analysis/brill-lost-dots/lead_check.py OUT.png"""
import csv, os, subprocess, sys, numpy as np
from PIL import Image
R = [r for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if r["title"].startswith("♐BRILL ") and os.path.exists(r["path"])]
pick = [R[i] for i in np.linspace(0, len(R) - 1, 60).astype(int)]; n = []; T = []
for r in pick:
    f = lambda s: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(s), "-i", r["path"], "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(50, 50, 3).astype(int)
    a, b = f(.5), f(3); bg = np.median(a.reshape(-1, 3), 0); m = lambda q: abs(q - bg).max(2) > 20; n.append(int((m(a) & m(b)).sum())); T.append(np.kron(a.astype(np.uint8), np.ones((4, 4, 1), np.uint8)))
print(len(R), "BRILL videos; 60 taken evenly. Pixels that differ from the background at both 0.5 and 3 s, per video:", sorted(n), "median", np.median(n))
Image.fromarray(np.vstack([np.hstack([np.pad(t, ((3, 3), (3, 3), (0, 0)), constant_values=90) for t in T[i:i+6]]) for i in range(0, 18, 6)])).save(sys.argv[1])
