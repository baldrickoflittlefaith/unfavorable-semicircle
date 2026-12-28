"""In which of DUAL's ten videos do the scattered points of GOLDEN lie?  Marks: CHECKS.txt in this folder.
From the project folder: nice PYTHON -B analysis/dual-page/v3/points.py > analysis/dual-page/v3/points.txt     (numpy, Pillow, matplotlib; under a minute)
Also draws points.png: DUAL laid out in rows of 769, darkened, with the points of count 2 on it."""
import sys, numpy as np; from PIL import Image; sys.path[:0] = ["analysis/shorter-pages", "analysis/dual-page"]; import kit; from kit import *
N = 769 * 769; g = np.fromfile("viewer/composites/one-offs/golden.rgb", np.uint8).reshape(-1, 3)[:N].astype(int)
d = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]).astype(int); video = np.arange(N) // 60000
p = d[np.minimum(np.arange(N) * 2 + 1, len(d) - 1)]
# count 1: the rule of analysis/dual-lock/check/golden_dual_slides.py
near, near2 = np.abs(g - np.roll(g, 1, 0)).max(1), np.abs(g - np.roll(g, -1, 0)).max(1); odd = np.flatnonzero((near > 40) & (near2 > 40) & (np.ptp(g, 1) > 40)); G = g[odd]
def rows(k):       # points, and rows that hold one, in each video
    i = odd[np.abs(G - p[(odd - k) % N]).max(1) <= 6]; return np.bincount(video[i], minlength=10), np.array([len(set(i[video[i] == v] // 769)) for v in range(10)])
a, r = rows(0); rng = np.random.default_rng(21); S = np.array([rows(int(k))[1] for k in rng.integers(2000, N - 2000, 3000)])
print("COUNT 1, points", a.sum(), "by video", a.tolist(), "\n  rows with a point", r.tolist(), "\n  3,000 slides, average", S.mean(0).round(1).tolist(), "highest", S.max(0).tolist(), "\n  above the highest:", (r > S.max(0)).tolist())
# count 2: the rule of analysis/mnat-repo/pictures/hole.py
Q = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int); D = d[::2][:N].reshape(769, 769, 3); q = (Q // 4) @ np.array([4096, 64, 1]); u, i, n = np.unique(q, return_inverse=True, return_counts=True)
hit = (np.abs(Q - D).max(2) <= 4) & (n[i].reshape(769, 769) <= 5) & (Q.max(2) > 40); y, x = np.nonzero(hit); v = video[y * 769 + x]; w = (y % 2 == 1) & (x % 2 == 1); al, od = np.bincount(v, minlength=10), np.bincount(v[w], minlength=10)
print("COUNT 2, points", len(y), "by video", al.tolist(), "\n  on odd rows and odd columns", od.tolist(), "\n  mark passed:", ((od >= 5) & (od >= .9 * al)).tolist())
f = np.flatnonzero(w); print("first and last point: place", y[f[0]] * 769 + x[f[0]], "and", y[f[-1]] * 769 + x[f[-1]], "of", N, "| in the place of the rectangle:", int(((y[w] >= 19) & (y[w] <= 121) & (x[w] >= 489) & (x[w] <= 614)).sum()))
im, dr = sheet(890); X0, Y0 = 60, 75; im.paste(Image.fromarray((D * .38).clip(0, 255).astype(np.uint8)), (X0, Y0)); words(dr, X0, 48, "DUAL, darkened, and its points that stand in GOLDEN", INK, 34)
for a, b in zip(y[w], x[w]): dr.ellipse([X0 + b - 4, Y0 + a - 4, X0 + b + 4, Y0 + a + 4], fill="#fff36b")
dr.rectangle([X0 + 489, Y0 + 19, X0 + 614, Y0 + 121], outline="#ffffff", width=4)
for k in range(10):
    t, b = Y0 + k * 60000 / 769, Y0 + min((k + 1) * 60000 / 769, 769); dr.line([X0 + 769, b, X0 + 925, b], fill="#55555a", width=2); words(dr, X0 + 785, (t + b) / 2 + 12, f"DUAL {k}", DIM, 34)
im.save("analysis/dual-page/v3/points.png", optimize=True)
