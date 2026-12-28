"""How far apart are alike frames? The row length of the second channel's flat pictures.
Run from the project folder: nice python3 -I analysis/second-pages/widths.py > analysis/second-pages/widths.txt
Each frame's brightness is compared with the frame LAG later (correlation: 1 identical, 0 unrelated), for LAG 5 to a third of the video, at most 2,200.
'hp' first takes off the average of the 9 frames around each frame, so that slow drifts do not count."""
import numpy as np
C = "viewer/composites/"
def corr(y, lag):
    a, b = y[:-lag], y[lag:]; return ((a - a.mean()) * (b - b.mean())).mean() / (a.std() * b.std())
def load(v):
    fs = [C + f"series/broad-{i}.rgb" for i in range(10)] if v == "broad" else [C + f"one-offs/{v}.rgb"]
    return np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for f in fs]).astype(np.float32) @ np.float32([.299, .587, .114])
def scores(y, lags):
    return np.array([corr(y, l) for l in lags])
for v in ["fold", "bring", "diagonal", "jalvinsach", "rapid", "golden", "broad", "crimp", "recover"]:
    y = load(v); n = len(y); lags = np.arange(5, min(n // 3, 2200))
    if n > 300000: lags = np.arange(300, 1100)
    for name, z in (("as is", y), ("hp", y - np.convolve(y, np.ones(9) / 9, "same"))):
        s = scores(z, lags); o = np.argsort(-s)[:10]
        print(f"{v:11s} {name:6s} frames {n}  median {np.median(s):.3f}  top:", " ".join(f"{lags[i]}:{s[i]:.3f}" for i in o), flush=True)
# BRING: the row length with a part of a frame, from pictures many rows apart
y = load("bring"); z = y - np.convolve(y, np.ones(9) / 9, "same")
print("\nbring, best lag near k rows of 73.5:")
for k in range(1, 41):
    l = np.arange(max(5, int(73.5 * k) - 6), int(73.5 * k) + 8); s = scores(y, l); i = s.argmax()
    if s[i] > .1: print(f"  {k} rows: lag {l[i]} ({s[i]:.3f}) = {l[i] / k:.3f} a row")
