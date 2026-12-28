"""The main figures of the page DUAL, measured again from the saved colours, apart from the older scripts.  From the project folder: nice PYTHON -B analysis/dual-page/measure.py > analysis/dual-page/measure.txt
Raw colours, two frames a point. Also writes pieces.tsv: the 18 pieces of analysis/dual-raw/dual-pieces-raw.tsv, numbered from the nearest front to the farthest."""
import csv, sys, numpy as np; from scipy.ndimage import gaussian_filter1d; from scipy.signal import find_peaks; sys.path.insert(0, "analysis/dual-page"); from skin import points
a = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]).astype(float); P = points(); rng = np.random.default_rng(1)
print(len(a), "frames |", len(P), "points | 769 x 769 =", 769 ** 2, "| triangles", len(P) // 3, "and", len(P) % 3, "point | last frame of DUAL 9 at %.1f s" % ((len(a) - 9 * 120000) / 30))
print("both frames of a point equal in %.1f%% of points; different colours %d" % (100 * (a[::2] == a[1::2]).all(1).mean(), len(np.unique(a, axis=0))))
print("size, 0.02 to 99.98%:", np.ptp(np.percentile(P, [.02, 99.98], axis=0), axis=0).round(1), "| all: blue", P[:, 2].min(), "to", P[:, 2].max(), "| darkest: largest of the three colours at least", P.max(1).min())
m = (np.diff(P, axis=0) ** 2).sum(1); print("squared move from a point to the next, by place in the group of three:", [round(m[k::3].mean(), 2) for k in range(3)])
one = [(np.diff(P[k * 60000:(k + 1) * 60000], axis=0) ** 2).sum(1) for k in range(10)]; print("   by video, from group to group:", [round(x[2::3].mean(), 1) for x in one])
# order by boxes: the cube of analysis/dual-solid/work.py; share of random pairs in the wrong order
MID, SIDE = np.array([124.05, 127.8, 60.82]), 251.3; u = ((P - MID) * [1, 1, -1] / SIDE + .5).clip(0, .999999); q = (u * 2 ** 16).astype(np.int64); code = np.zeros(len(P), np.int64)
for b in range(16):
    for c, w in ((0, 4), (1, 2), (2, 1)): code |= ((q[:, c] >> b & 1) * w) << 3 * b
i, j = np.sort(rng.integers(0, len(P), (2, 1000000)), 0); ok = i < j; i, j = i[ok], j[ok]; w = lambda i, j: 100 * (code[i] > code[j]).mean()
print("pairs in the wrong order: all points %.2f%% | without the last 5,461 points %.2f%% | shuffled %.1f%%" % (w(i, j), w(i[j < 585900], j[j < 585900]), w(*rng.permutation(len(P))[np.stack([i, j])])))
near = np.abs(u - .5).min(1) * SIDE < 1.5; print("within 1.5 levels of a cut through the middle: last 5,461 points %.0f%%, the others %.0f%%" % (100 * near[585900:].mean(), 100 * near[:585900].mean()))
for c, n in enumerate(("red", "green", "blue")):
    h = gaussian_filter1d(np.bincount(P[:, c].round().astype(int), minlength=256).astype(float), 1.5); k = np.flatnonzero(h > 0); mid = np.median(h[k]); p, d = find_peaks(h, prominence=.25 * mid); print(n, "peaks of the count (place, standing out by, as a share of the middle count):", [(int(x), round(float(y / mid), 2)) for x, y in zip(p, d["prominences"])])
R = sorted(csv.DictReader(open("analysis/dual-raw/dual-pieces-raw.tsv"), delimiter="\t"), key=lambda r: float(r["front"]))
with open("analysis/dual-page/pieces.tsv", "w") as f:
    K = [k for k in R[0] if k != "piece"]; f.write("\t".join(["number"] + K) + "\n"); [f.write("\t".join([str(n + 1)] + [r[k] for k in K]) + "\n") for n, r in enumerate(R)]
F = np.array([float(r["front"]) for r in R]); print("fronts of the 18 pieces:", F.astype(int).tolist()); L = np.array([12, 34, 55, 81])
for t in (1, 2, 3, 5): print("   within %d levels of 12, 34, 55 or 81: %d" % (t, (np.abs(F[:, None] - L).min(1) <= t).sum()))
print("steps between the four fronts:", np.diff(L), "| Remesh at depth 8 in this cube: boxes of %.2f levels; larger boxes:" % (SIDE / 256), [round(SIDE / 2 ** k, 1) for k in range(3, 8)])
print("cuts of the cube along blue, boxes of 15.7 levels:", (MID[2] - SIDE / 2 + SIDE / 16 * np.arange(5, 12)).round(1)); v = [r for r in R if r["own_back"] == "yes"]; print("own back seen:", len(v), "of 18; of these sloping", sum(r["back_shape"] == "sloping" for r in v))
