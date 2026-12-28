"""The middle of DUAL's cube without any fit of a cube: separate check of M1.  From the project folder: nice PYTHON -B analysis/dual-page/v2/middle.py > analysis/dual-page/v2/middle.txt
From the saved colours. The list before its tail falls into eight stretches, one a box. For each colour, the four pairs of boxes on both sides of a cut are compared: the cut is the level that parts their points with the fewest on the wrong side."""
import numpy as np
P = np.concatenate([np.fromfile(f"viewer/composites/series/dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]).astype(float)
P = P.reshape(-1, 2, 3).mean(1)[:585900]; T = P.reshape(-1, 3, 3).mean(1)
# ends of the eight stretches, found from the list alone: seven places that part it best, by the first two changes of each box (start: counts in analysis/dual-solid/end.txt)
n = np.array([17200, 27452, 49187, 16077, 14307, 16026, 34567, 22304]); e = np.r_[0, np.cumsum(n)] * len(T) // n.sum(); print("stretches of triangles, approximate ends", e)
S = [T[a + 1200:b - 1200] for a, b in zip(e[:-1], e[1:])]                    # 1,200 triangles left out at each end, since the ends are approximate
for c, name, bit, flip in ((0, "red", 4, 0), (1, "green", 2, 0), (2, "blue", 1, 1)):
    r = []
    for k in range(8):
        if k & bit: continue
        a, b = S[k][:, c], S[k | bit][:, c]; a, b = (b, a) if flip else (a, b); g = np.arange(40, 180, .1); w = np.array([(a > x).sum() + (b < x).sum() for x in g]); best = g[w == w.min()]; r.append(best.mean()); print(f"  {name}, boxes {k} and {k|bit}: cut at {best.mean():.1f} ({best.min():.1f} to {best.max():.1f}), on the wrong side {w.min()} of {len(a) + len(b)}")
    lo, hi = np.percentile(P[:, c], [.02, 99.98]); print(f"{name}: middle value of the cuts {np.median(r):.1f}; middle of the object {(lo + hi) / 2:.1f} ({lo:.1f} to {hi:.1f})")
