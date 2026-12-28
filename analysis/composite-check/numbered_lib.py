"""Reading the short clips; used by others.py (the same functions as in numbered.py)."""
import re, subprocess
from lib import *
T = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
def yuv(c): y, u, v = ((np.asarray(c, float) - [16, 128, 128]) * 255 / [219, 224, 224]).T; return np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], 1).clip(0, 255)
def frames(p, vf=[]):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:v:0", "-fps_mode", "passthrough", "-vf", "crop=iw/2:ih/2,scale=1:1:flags=area,format=rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, 3).astype(np.float32)
def spread(n, c, size): V = np.full((size, 3), np.nan, np.float32); ok = n < size; V[n[ok]] = c[ok]; return V
def series(k): z = np.load(f"analysis/blends/data/clips-{k}.npz"); n = np.array([int(re.search(r"\d+", str(s))[0]) for s in z["stem"]]); return n, yuv(z["whole"]), z["stem"]
