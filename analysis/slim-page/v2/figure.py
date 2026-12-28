"""start.png: the first six frames of the four SLIM videos, real frames enlarged, with the corner that each shows (start.py).   nice PYTHON -B analysis/slim-page/v2/figure.py   (project folder)"""
import glob, subprocess, sys, numpy as np
sys.path.insert(0, "analysis/shorter-pages"); import kit; from kit import *; kit.O = "analysis/slim-page/v2/"
im, d = sheet(920); X = lambda k: 172 + k * 138
for k, c in enumerate("cabbcd"):
    words(d, X(k) + 62, 50, str(k), DIM, 36, "ms"); words(d, X(k) + 62, 118, c if c != "d" else "next", ORANGE if c != "d" else DIM, 46 if c != "d" else 36, "ms")
words(d, 14, 50, "Frame", DIM, 36); words(d, 14, 116, "Corner", DIM, 36)
for i in range(4):
    f = glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0]
    px = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-frames:v", "6", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 50, 50, 3); y = 142 + i * 146; words(d, 14, y + 80, f"SLIM {i}", n=36)
    for k in range(6): put(im, px[k], X(k), y, 126, 134)
d.rectangle([X(3) - 7, 136, X(5) - 6, 142 + 4 * 146 - 6], outline=ORANGE, width=5)
words(d, 14, 780, "a, b, c: the three corners of the first square", INK, 36); words(d, 14, 836, "In the orange box the list is at its regular places", ORANGE, 36); words(d, 14, 892, "Frame 2 should show a, but shows b", DIM, 36)
save(im, "start.png")
