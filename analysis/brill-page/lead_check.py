"""The lead's own check: where in the 2022 picture do BRILL 50000 to 50099 fit? Colours read afresh, all three channels, every one of the million starting places. python3 -B analysis/brill-page/lead_check.py"""
import glob, re, subprocess, numpy as np
from PIL import Image
P = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB")).astype(float).reshape(-1, 3)
D = {}
for f in glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BRILL 500*"):
    n = int(re.search(r"BRILL (500\d\d)", f)[1]); b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; D[n] = np.median(np.frombuffer(b, np.uint8).reshape(-1, 3), 0)
k = np.array(sorted(D)); y = np.array([D[i] for i in k]); off = k - 50000; err = np.zeros(len(P) - 100)
for o, c in zip(off, y): err += np.abs(P[o:o + len(err)] - c).mean(1)
err /= len(k); o = np.argsort(err)[:5]; print(len(k), "videos. Mean colour difference (0 to 255), best places:", [(int(i // 1000) + 1, int(i % 1000), round(err[i], 1)) for i in o], "(row, column). At place 50,000 exactly: %.1f. Middle place: %.1f" % (err[50000], np.median(err)))
far = np.r_[err[:40000], err[60000:]]; print("best more than 10 rows away: %.1f" % far.min())
