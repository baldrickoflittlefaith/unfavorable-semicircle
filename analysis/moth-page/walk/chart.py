"""MOTH's chart from one video, and a prediction of another. Needs ffmpeg and numpy.
Run: python3 chart.py "MOTH 0.webm" "MOTH 55.webm"      Writes chart.png beside itself."""
import os, subprocess, sys
import numpy as np

def colours(video):                       # one mean colour for each frame
    c = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", video, "-map", "0:v:0", "-fps_mode", "passthrough",
         "-vf", "scale=1:1:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.uint8).reshape(-1, 3).astype(float)

# The basic sequence: frames for each colour, first row edge, last row edge. A falling pair is read backwards.
BASIC = [(54, 55, 99), (6, 99, 0), (18, 0, 99), (54, 55, 0), (18, 0, 99)]
ROUND = []
for slower, backwards in ((1, False), (3, True), (9, False), (3, True)):
    ROUND += [(slower * h, b, a) if backwards else (slower * h, a, b) for h, a, b in (BASIC[::-1] if backwards else BASIC)]
HOLD, A, B = np.array(ROUND).T
END = np.cumsum(HOLD * abs(B - A) * 99)

def place(n):                             # frame of the whole series -> row and column, both from 0
    n = np.asarray(n) % END[-1]
    part = np.searchsorted(END, n, "right")
    k = (n - (END - HOLD * abs(B - A) * 99)[part]) // HOLD[part]
    at = np.where(B[part] > A[part], A[part] * 99 + k, A[part] * 99 - 1 - k)
    return at // 99, at % 99

x = colours(sys.argv[1])
r, c = place(10000)
print("frames in the first video:", len(x), "  frames in one round:", END[-1])
print("frame 10,000: row", r + 1, "column", c + 1, " colour", x[10000].astype(int))

r, c = place(np.arange(len(x)))
total, count = np.zeros((99, 99, 3)), np.zeros((99, 99))
np.add.at(total, (r, c), x); np.add.at(count, (r, c), 1)
chart = total / count[..., None]
print("squares filled:", (count > 0).sum(), "of 9801; fewest frames in a square:", int(count.min()))
print("corners:", *(chart[i, j].round().astype(int) for i in (0, 98) for j in (0, 98)))
raw = chart.round().clip(0, 255).astype(np.uint8).repeat(8, 0).repeat(8, 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "792x792", "-i", "-",
                os.path.join(os.path.dirname(os.path.abspath(__file__)), "chart.png")], input=raw.tobytes(), check=True)

y = colours(sys.argv[2])
for name, start in (("right place", 55000000 - 1668), ("200,000 frames late", 55000000 - 1668 + 200000)):
    r, c = place(start + np.arange(len(y)))
    miss = abs(y - chart[r, c]).max(1)
    print(f"second video, {name}: mean miss {miss.mean():.2f} levels, over 8 levels: {(miss > 8).sum()} of {len(y)}")
