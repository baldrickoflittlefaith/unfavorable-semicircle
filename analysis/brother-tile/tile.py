"""Tile BROTHER with the repeated frames removed, and measure whether its edges join.
python3 -I analysis/brother-tile/tile.py      Input: viewer/composites/series/brother-*.rgb (32 videos; the second upload of 2 is left out)."""
import re
from pathlib import Path
import numpy as np
from PIL import Image
D, OUT = Path("viewer/composites/series"), Path("analysis/brother-tile")
F = sorted((f for f in D.glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0]))
x = np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for f in F]).astype(float)
# 23 pictures a second saved as 30 frames a second: average the frames that belong to each true pixel, video by video
P = []
for f in F:
    a = np.fromfile(f, np.uint8).reshape(-1, 3).astype(float); k = np.round(np.arange(len(a)) * 23 / 30).astype(int)
    P.append(np.stack([np.bincount(k, a[:, c]) for c in range(3)], 1) / np.bincount(k)[:, None])
print(len(F), "videos,", len(x), "frames, pixels per video", sorted({len(p) for p in P}), "total", sum(map(len, P)))
P = np.concatenate(P); g = np.log1p(P.sum(1)); g = (g - g.mean()) / g.std()
# 1. Does the reading order itself wrap?  Similarity of pixels exactly w apart, for every w
n = len(g); S = np.fft.rfft(g, 1 << 20); ac = np.fft.irfft(abs(S) ** 2)[:3000] / n
sd = ac[1200:3000].std(); top = np.argsort(-ac[100:1100])[:8] + 100
print("best row lengths:", [(int(w), round(ac[w] / sd, 1)) for w in top])
# 2. Side edges.  In reading order the end of one row runs into the start of the next, so ask how alike neighbours are ACROSS the seam compared with inside
def seam(w, lines=6):
    h = n // w; I = g[:h * w].reshape(h, w); out = {}
    near = lambda A, B: np.corrcoef(A.ravel(), B.ravel())[0, 1]
    inside = [near(I[:, c], I[:, c + 1]) for c in range(20, w - 20, 7)]
    out["sides: inside"] = np.mean(inside); out["sides: across the join"] = near(I[:-1, -1], I[1:, 0])
    far = [near(I[:-s, -1], I[s:, 0]) for s in range(2, 60)]; out["sides: wrong rows, best"] = max(far)
    rows = [near(I[r], I[r + 1]) for r in range(20, h - 20, 7)]; out["top/bottom: inside"] = np.mean(rows)
    sh = [near(I[-1], np.roll(I[0], s)) for s in range(w)]; b = int(np.argmax(sh)); out["top/bottom: no shift"] = sh[0]
    out["top/bottom: best shift"] = (b if b < w / 2 else b - w, round(sh[b], 3)); out["top/bottom: 99% of shifts"] = np.quantile(sh, .99)
    return h, {k: (round(float(v), 3) if not isinstance(v, tuple) else v) for k, v in out.items()}
for w in (510, 511, 512, 513): print("width", w, *seam(w))
def pic(w, nx, ny, name, shear=0, scale=1):
    """The endless plane: the pixel at column c, row r is number (r * w + c) of the reading order, wrapping at the end."""
    H, W = ny * (n // w), nx * w; r, c = np.mgrid[0:H, 0:W]; i = (r * w + c) % n
    a = np.clip(P[i] * 1.6, 0, 255).astype(np.uint8); im = Image.fromarray(a)
    im = im.resize((W * scale, H * scale), 0); im.save(OUT / name); return im
pic(511, 1, 1, "brother-511-one.png", scale=2); a = pic(511, 3, 3, "brother-511-tiled.png"); b = pic(512, 3, 3, "brother-512-tiled.png")
s = Image.new("RGB", (2 * 1100, 1100), "#444"); s.paste(a.resize((1095, 1095), 3), (0, 0)); s.paste(b.resize((1095, 1095), 3), (1105, 0)); __import__("os").makedirs("work", exist_ok=True); s.save("work/tiles.png")
