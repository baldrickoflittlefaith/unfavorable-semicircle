"""The lead's own check: dots in 300 dark BRILL videos after 21001 (background 25 to 70), all frames averaged; a dot stands more than 12 levels out in any of red, green, blue-ish brightness and is the strongest in its 3 x 3.
Also where the way the files are coded changes. python3 -B lead_check.py"""
import csv, os, re, subprocess, collections, numpy as np
R = {int(m[1]): r["path"] for r in csv.DictReader(open("analysis/videos.csv", encoding="utf-8")) if (m := re.fullmatch(r"♐BRILL (\d+)", r["title"])) and os.path.exists(r["path"])}
prof = lambda n: subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=profile", "-of", "csv=p=0", R[n]], capture_output=True, text=True).stdout.strip()
for n in (5, 5000, 12000, 20990, 20999, 21000, 21001, 21002, 21003, 21004, 21010, 25000, 29270): print(n, prof(n) if n in R else "missing", os.path.getsize(R[n]) if n in R else "")
C = collections.Counter(); k = 0; rng = np.random.default_rng(1); ks = np.array(sorted(n for n in R if n > 21002))
for n in rng.permutation(ks):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", R[int(n)], "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout; y = np.frombuffer(b, np.uint8).reshape(-1, 50, 50).mean(0); g = np.median(y)
    if not 25 < g < 70: continue
    d = np.abs(np.pad(y - g, 1)); nb = np.max([np.roll(d, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j], 0); C[int(((d > 12) & (d > nb))[1:-1, 1:-1].sum())] += 1; k += 1
    if k == 300: break
print("dots found: how many of 300 videos", dict(sorted(C.items())))
