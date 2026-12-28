"""T1, second rule: a blurred spot is what survives a median filter of 5 x 5. nice PYTHON -B analysis/reddit-reading/dot49999b.py > analysis/reddit-reading/dot49999b.txt"""
import glob, subprocess, numpy as np
from PIL import Image
from scipy.ndimage import median_filter, gaussian_filter
f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdin=subprocess.DEVNULL, capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50).astype(np.float32)
d = v - np.median(v, axis=(1, 2), keepdims=True)
m = np.concatenate([median_filter(d[i:i + 2000], size=(1, 5, 5)) for i in range(0, len(d), 2000)])
s = m.reshape(len(m), -1); far = np.abs(s).max(1); place = np.abs(s).argmax(1); x, y = place % 50, place // 50
print("blurred spot, grey levels:", ", ".join(f"{q}% {np.percentile(far, q):.0f}" for q in (50, 90, 99, 99.9, 100)), "; frames with 3 or more:", (far >= 3).sum(), "of", len(far))
a, b = 960 * 30, 975 * 30
print("16:00 to 16:15: frames with 3 or more:", (far[a:b] >= 3).sum(), "of 450, highest", far[a:b].max())
def run(i): 
    w = slice(i, i + 20); return (far[w] >= 3).all() and (np.diff(x[w]) > 0).mean() >= .75
h = [i for i in range(len(far) - 20) if run(i)]; print("runs of 20 frames that move right:", len(h), [f"{i//1800}:{i/30%60:04.1f}" for i in h[:20]])
g = np.stack([gaussian_filter(np.clip(d[i:i + 5], -40, 40).mean(0), 2) for i in range(a, b, 5)]); p = np.abs(g).reshape(len(g), -1); q = p.argmax(1)
print("mean of 5 frames, smoothed, place x of the strongest spot from 16:05 to 16:10:", [int(k % 50) for k in q[30:60]], "strength", np.round(p.max(1)[30:60], 1).tolist())
t = list(range(966 * 30 - 15, 966 * 30 + 105, 3)); im = np.concatenate([np.concatenate([np.pad(v[i], 1, constant_values=255) for i in t[r:r + 10]], 1) for r in range(0, 40, 10)], 0)
Image.fromarray(im.astype(np.uint8)).resize((im.shape[1] * 3, im.shape[0] * 3), 0).save("analysis/reddit-reading/dot49999-frames.png")
