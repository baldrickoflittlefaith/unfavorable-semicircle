"""The cube, the spacing of the corners and the lid: marks in CHECKS.txt.  From the project folder: nice PYTHON -B analysis/dual-page/v2/marks.py DUALSOLID_WORK DUALFACES_WORK OLDBLENDER_WORK controls|dual > analysis/dual-page/v2/marks-controls.txt (marks-dual.txt)
Reads the lists saved on 23 December 2026 (analysis/dual-solid/run.sh and analysis/dual-faces/run.sh make them). Blender is not run."""
import sys, os
sys.path[:0] = ["analysis/dual-solid", "analysis/point-order"]
W, F, O, what = sys.argv[1:5]
import numpy as np
from scipy.spatial import cKDTree
from work import MID, SIDE, FLIP, level, tris
from cube import fit; from orders import pairs
np.set_printoptions(suppress=True, precision=3, linewidth=200)
Q = [.02, 99.98]; WAY = ((1, 1, -1), (0, 1, 2)); fr = np.arange(.5, 1.5001, .001)

def corners(f):
    z = np.load(f); V, L, S = z["V"].astype(float), z["L"], z["S"]; s = np.r_[0, np.cumsum(S)]; T = []
    three, four = np.flatnonzero(S == 3), np.flatnonzero(S == 4); a, b = s[three], s[four]
    T = np.concatenate([np.stack([L[a], L[a+1], L[a+2]], 1), np.stack([L[b], L[b+1], L[b+2]], 1), np.stack([L[b+2], L[b+3], L[b]], 1)])
    k = np.concatenate([three * 2, four * 2, four * 2 + 1]); return V, T[np.argsort(k, kind="stable")]

def cube(name, P, true=None, cut=.9907):
    P = P[:int(len(P) * cut)]; r = []
    for half in (0, 1):
        for seed in (0, 1, 2):
            p = P[half::2]; p = p[::max(1, len(p) // 60000)]; b, c, s, lo, hi = fit(p, *WAY, pairs(len(p)), seed); r.append((*c, s))
    m = np.median(r, 0); print(f"CUBE {name}: middle {m[:3].round(2)} side {m[3]:.2f} | spread of the six fits {np.std(r, 0).round(2)}", end="")
    print("" if true is None else f" | known {np.round(true, 2)} miss {(m - true).round(2)}", flush=True); return m

def extent(name, P):
    lo, hi = np.percentile(P, Q, 0); print(f"EXTENT {name}: from {lo.round(1)} to {hi.round(1)} | sides {(hi - lo).round(1)} | middle {((lo + hi) / 2).round(1)}", flush=True); return lo, hi

def spacing(name, T, solid, f0):
    """T: triangles in levels; solid: (middles, directions)"""
    t = cKDTree(solid[0]); d, i = t.query(T.mean(1)); N = np.abs(solid[1][i]); C = []; n = []
    for a in range(3):
        x = T[(N[:, a] > .97) & (d < 4)].reshape(-1, 3)
        for b in range(3):
            if b != a: C.append(np.array([np.abs(np.exp(2j * np.pi * f * x[:, b]).mean()) for f in fr])); n.append(len(x))
    R = np.sqrt((np.array(C) ** 2).mean(0)); at = np.abs(fr - f0) <= .004; other = (fr >= .6) & (fr <= 1.4) & ~at & (np.abs(fr - 1) > .006); j = np.flatnonzero(other)[R[other].argmax()]
    print(f"SPACING {name}: corners used {n[::2]} | at {f0:.4f} a level {R[at].max():.4f}, highest elsewhere {R[j]:.4f} at {fr[j]:.3f}, middle elsewhere {np.median(R[other]):.4f}, at 1.000 {R[np.abs(fr-1)<.0006].max():.4f} | mark {'PASSED' if R[at].max() > R[j] else 'MISSED'}", flush=True); return R

def surf(V, F):
    e = V[F]; n = np.cross(e[:, 2] - e[:, 0], e[:, 3] - e[:, 1]); return e.mean(1), n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12)
def solid(n): z = np.load(f"{W}/{n}"); return surf(z["V"], z["F"])

if what == "controls":
    D = solid("D-1.5.npz"); z = np.load(f"{W}/D-1.5.npz"); extent("DUAL's rebuilt solid, put in", z["V"].astype(float))
    V, T = corners(f"{O}/Dk@smooth-8.npz"); extent("the same after Remesh", level(V)); V, T = corners(f"{O}/Dk@smooth-8+unsub=2.npz"); X = level(V)[T]; extent("and after Un-Subdivide twice", X.reshape(-1, 3))
    B = np.load(f"{W}/ctlB.npy"); extent("and after our video", B.reshape(-1, 3))
    cube("ctlB", B.reshape(-1, 3), np.r_[MID, SIDE])
    os.environ["CUBE"] = "E"; import importlib, work; importlib.reload(work); cube("ctlE, the ball", np.load(f"{W}/ctlE.npy").reshape(-1, 3), np.r_[work.MID, work.SIDE])
    f0 = 256 / SIDE; spacing("calculated list", X, D, f0); rng = np.random.default_rng(3)
    # one corner, one error each time it is sent
    for s in (0, .3, .42, .6, 1.1): spacing(f"calculated list, whole levels, error {s}", np.rint(X) + rng.normal(0, s, X.shape) if s else np.rint(X), D, f0)
    spacing("ctlB, through our video", B, solid("B-1.5.npz"), f0)
    sys.path[:0] = ["analysis/dual-faces"]; from decode import rgb
    L = np.concatenate([rgb(np.load(f"{F}/fend-{v}-webm.npy"))[2:50002] for v in range(20)])[88209:88209 + 303930 * 3].reshape(-1, 3, 3).astype(float)
    z = np.load(f"{O}/sheet-8-SMOOTH.npz"); V, S = z["V"].astype(float), z["F"]; C3 = np.load(f"{O}/chart3.npy").astype(float).reshape(-1, 3); side = np.ptp(C3, 0).max() / .9; mid = (C3.min(0) + C3.max(0)) / 2; print("FEND's cube from its input: middle", mid, "side", round(side, 2))
    spacing("FEND's calculated list", V[S][:, :3], surf(V, S), 256 / side); spacing("FEND as sent", L, surf(V, S), 256 / side)
    # lid
    sys.argv = ["x", F, O]; sys.path[:0] = ["analysis/mnat-round19"]; from fend19 import sheet
    off = np.abs(V[:, 2] - sheet(V)); G = V[S].mean(1); g = cKDTree(np.c_[C3])
    far = g.query(V)[0] > 8; u = ((V - mid) / side + .5) * 256; w = u - np.floor(u)
    for n, k in (("over 8 levels from the net", far), ("the others", ~far)): print(f"LID corners {n}: {k.sum()} | place in the small box, middle {np.median(w[k], 0).round(3)} | within 0.01 of the middle of the box on all axes {(np.abs(w[k] - .5) < .01).all(1).mean():.3f}, on blue {(np.abs(w[k][:, 2] - .5) < .01).mean():.3f}")
else:
    P = tris(F); lo, hi = extent("DUAL as sent", P.reshape(-1, 3)); m = cube("DUAL", P.reshape(-1, 3)); print("middle of cube less middle of object", (m[:3] - (lo + hi) / 2).round(2), "| 0.9 x side", round(.9 * m[3], 2), "| box that Remesh would have had to be given, where it is the longest side: from", (m[:3] - .45 * m[3]).round(1), "to", (m[:3] + .45 * m[3]).round(1))
    q = P.reshape(-1, 3); print("lowest and highest corners in green:", np.sort(q[:, 1])[[0, 10, 50, 100, 200]].round(1), np.sort(q[:, 1])[[-1, -11, -51, -101, -201]].round(1))
    spacing("DUAL as sent", P, solid("D-1.5.npz"), 256 / SIDE)
