"""STEM beside BREADTH.   nice PYTHON -B analysis/turned-shapes/figure.py      (after breadth_groups.py and stem_squares.py)"""
import sys; sys.path[:0] = ["analysis/turned-shapes", "analysis/diagrams-sound"]; from common import *; from look import *
S = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100.; P = np.concatenate([raw(f"series/breadth-{v}") for v in (0, 1)]); c = np.median(P, 0); G = np.concatenate([np.load(f"{TMP}/breadth-{v}-groups.npy")[:-1] for v in (0, 1)]); b = np.where(np.isnan(G[:, 1]), G[:, 3], G[:, 1])
f, ax = plt.subplots(2, 3, figsize=(24, 17)); f.subplots_adjust(left=.02, right=.98, top=.87, bottom=.03, wspace=.06, hspace=.3); f.text(.02, .955, "STEM", fontsize=40, color=ORANGE, weight="bold"); f.text(.02, .455, "BREADTH", fontsize=40, color=BLUE, weight="bold")
d = {"B": (13440, 15540), "D": (17060, 19110), "E": (19200, 21380), "F": (23600, 25680)}; m = np.median(S[29500:49000], 0)
q = S[7:] - S[7:].mean(0); v = np.linalg.svd(q, full_matrices=False)[2]; p = q @ v.T; on = np.zeros(len(p), bool); [on.__setitem__(slice(a - 7, e - 7), True) for a, e in ((11230, 13260), (15600, 16880), *d.values())]
x = ax[0, 0]; x.scatter(*p[~on][:, [0, 2]].T, s=2, lw=0, c=DIM, alpha=.5); x.scatter(*p[on][:, [0, 2]].T, s=4, lw=0, c=ORANGE); x.set_title("The whole shape", pad=14)
a, e = d["F"]; y = S[a:e]; mm = np.median(y, 0); w = np.linalg.svd(y - mm, full_matrices=False)[2]; g = (y - mm) @ w[:2].T; x = ax[0, 1]; x.scatter(*g.T, s=16, lw=0, c=ORANGE); x.set_title("One disc, face on: round", pad=14)
x = ax[0, 2]; x.scatter(*g.T, s=5, lw=0, c=DIM, alpha=.6); h = (S[23800:24056] - mm) @ w[:2].T      # one patch of 16 rows of 16
for t in range(16): x.plot(*h[t * 16:t * 16 + 16].T, "o-", color=INK if t % 2 else ORANGE, ms=6, lw=3)
x.set_title("How it is drawn: rows of 16,\na quarter at a time", pad=14)
R = P - c; r = np.linalg.norm(R, axis=1); n = {"R=G": (1, -1, 0), "G=B": (0, 1, -1), "R=B": (1, 0, -1)}; o = np.zeros(len(P), bool)
for z in n.values(): o |= (np.abs(R @ np.array(z)) / 2 ** .5 < 3) & ((r > 95) | (r > 55) & (r < 78))
ex, ey = np.array([1, -1, 0]) / 2 ** .5, np.array([1, 1, -2]) / 6 ** .5; u = R @ np.c_[ex, ey]; x = ax[1, 0]; x.scatter(*u[~o][::2].T, s=1.5, lw=0, c=DIM, alpha=.5); x.scatter(*u[o].T, s=5, lw=0, c=BLUE); x.set_title("The whole shape: three discs edge-on", pad=14)
z = np.array([0, 1, -1]) / 2 ** .5; k = np.abs(R @ z) < 2.5; e1, e2 = np.array([1, 0, 0]), np.array([0, 1, 1]) / 2 ** .5; x = ax[1, 1]; t = R[k] @ np.c_[e1, e2]; t = t + np.random.default_rng(0).uniform(-.5, .5, t.shape); fr = o[k]; x.scatter(*t[~fr].T, s=2, lw=0, c=DIM); x.scatter(*t[fr].T, s=6, lw=0, c=BLUE); x.set_title("One disc, face on: longer one way", pad=14)
B = b[200000:200060] - c; rr = np.linalg.norm(B, axis=1); K = np.flatnonzero(rr > 70)[:32]; B = B[K[0]:K[0] + 32]; ww = np.linalg.svd(B - B.mean(0), full_matrices=False)[2]; B = (B - B.mean(0)) @ ww[:2].T; x = ax[1, 2]; x.plot(*B[:16].T, "o-", color=BLUE, ms=11, lw=3); x.plot(*B[16:].T, "o-", color=INK, ms=11, lw=3); x.set_title("How the balls are drawn:\nrings of 16 steps", pad=14)
for x in ax.ravel(): bare(x); x.set_aspect("equal")
f.savefig("analysis/turned-shapes/stem-beside-breadth.png", dpi=62)
