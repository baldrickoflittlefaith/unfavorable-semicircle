"""T1: does a spot move across the frames of BRILL 49999? nice PYTHON -B analysis/reddit-reading/dot49999.py > analysis/reddit-reading/dot49999.txt"""
import glob, subprocess, numpy as np
from PIL import Image
f = [x for x in glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")][0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50).astype(np.float32)
d = v - np.median(v, axis=(1, 2), keepdims=True)
s = d.reshape(len(d), -1); far = np.abs(s).max(1); place = np.abs(s).argmax(1); x, y = place % 50, place // 50
print(len(v), "frames; largest distance of a pixel from its frame's median: " + ", ".join(f"{q}% {np.percentile(far, q):.0f}" for q in (50, 90, 99, 99.9, 100)))
a, b = 16 * 60 * 30, (16 * 60 + 15) * 30
print("16:00 to 16:15:", ", ".join(f"{q}% {np.percentile(far[a:b], q):.0f}" for q in (50, 90, 99, 100)))
print("frames with 3 or more:", (far >= 3).sum(), "of", len(far), "; in 16:00 to 16:15:", (far[a:b] >= 3).sum(), "of", b - a)
def runs(lo, hi):
    best = 0
    for i in range(lo, hi - 20):
        w = slice(i, i + 20)
        if (far[w] >= 3).all():
            best = max(best, (np.diff(x[w]) > 0).mean())
    return best
w = [(k, runs(k * 300, min((k + 1) * 300 + 20, len(far)))) for k in range(len(far) // 300)]
print("best share of steps to the right in 20 frames with a spot, by 10 seconds; the ten highest:", [(f"{k*10//60}:{k*10%60:02d}", round(float(r), 2)) for k, r in sorted(w, key=lambda t: -t[1])[:10]])
o = np.argsort(-far)[:12]; print("frames with the strongest spot:", [(f"{i/30//60:.0f}:{i/30%60:05.2f}", int(far[i]), int(x[i]), int(y[i])) for i in sorted(o)])
t = range(966 * 30 - 10, 966 * 30 + 110, 5)
im = np.concatenate([np.concatenate([np.clip(128 + 8 * d[i], 0, 255) for i in list(t)[r:r + 8]], 1) for r in (0, 8, 16)], 0)
Image.fromarray(im.astype(np.uint8)).resize((1600, 600), 0).save("analysis/reddit-reading/dot49999.png")
