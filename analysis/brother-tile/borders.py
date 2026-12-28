"""BROTHER on exactly 512 x 512 pixels: is it slanted, and do opposite edges join up when it is tiled?
python3 -I analysis/brother-tile/borders.py   (same input as tile.py)"""
import re
from pathlib import Path
import numpy as np
from PIL import Image
D, OUT, N = Path("viewer/composites/series"), Path("analysis/brother-tile"), 512
F = sorted((f for f in D.glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0]))
x = np.concatenate([np.fromfile(f, np.uint8).reshape(-1, 3) for f in F]).astype(float)
k = np.minimum((np.arange(len(x)) * (N * N / len(x))).astype(int), N * N - 1)   # spread the frames evenly over 512*512 pixels
P = np.stack([np.bincount(k, x[:, c], N * N) for c in range(3)], 1) / np.maximum(1, np.bincount(k, minlength=N * N))[:, None]
J = P.reshape(N, N, 3); g = np.log1p(J.sum(2)); r, c = np.mgrid[0:N, 0:N]
like = lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1]
print("slant: likeness of each row with the next", {s: round(like(g[r, (c + s * r) % N][:-1], g[r, (c + s * r) % N][1:]), 3) for s in (-2, -1, 0, 1, 2)})
def edge(name, a, first, last):
    """a[i] are lines. Likeness of the last line with the first, at every shift, against neighbouring lines inside."""
    inside = np.array([like(a[i], a[i + 1]) for i in range(N - 1)]); sh = np.array([like(last, np.roll(first, s)) for s in range(N)])
    near = {s: round(sh[s], 3) for s in range(-3, 4)}; b = int(sh.argmax())
    print(name, "| inside: median", round(np.median(inside), 3), "lowest 5%", round(np.quantile(inside, .05), 3), "| edges meeting, by shift", near,
          "| best shift", b if b < N / 2 else b - N, round(sh.max(), 3), "| share of shifts as good as no shift", round((sh >= sh[0]).mean(), 3))
edge("top and bottom", g, g[0], g[-1]); edge("left and right", g.T, g[:, 0], g[:, -1])
im = lambda a: Image.fromarray(np.clip(a * 1.6, 0, 255).astype(np.uint8))
im(np.tile(J, (2, 2, 1))).save(OUT / "brother-tiled.png"); im(np.roll(J, (256, 256), (0, 1))).resize((1024, 1024), 0).save(OUT / "brother-edges-in-the-middle.png")
