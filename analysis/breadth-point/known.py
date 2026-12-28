"""Known answers for B1, B2 and S1: CULLET and STEM through the same functions.   nice PYTHON -B analysis/breadth-point/known.py > analysis/breadth-point/known.txt"""
import numpy as np, sys; sys.path.insert(0, "analysis/breadth-point"); sys.argv = sys.argv[:1] + ["."]; from spin import *; from list import edges, quads
raw_ = lambda n: np.fromfile("viewer/composites/one-offs/" + n + ".rgb", np.uint8).reshape(-1, 3).astype(float)
def show(nm, Q):
    r = [(n, *edges(Q, n)[:4]) for n in range(1, 41)]; med = np.median([x[2] for x in r]); r.sort(key=lambda x: -x[2]); print(f"{nm}: share of faces with an edge equal to an edge n later, five highest n (middle of n = 1 to 40: {med:.4f}):"); [print(f"   {n:2d} later: {s:.3f} of {k}; opposite {o}, same way {w}") for n, k, s, o, w in r[:5]]
for nm in ("cullet", "stem"):
    p = raw_(nm); p = p[:len(p) // 6 * 6]; q = p.reshape(-1, 6, 3); show(nm.upper(), np.stack([(q[:, 0] + q[:, 5]) / 2, q[:, 1], (q[:, 2] + q[:, 3]) / 2, q[:, 4]], 1))
    n = min(len(p), 60000); g = np.arange(n) // 6; c = C6[np.arange(n) % 6]; best = max((score(p[:n], *(lambda r: (r[1], r[3]))(model(p[:n], g, c, s, *fit(p[:n], g, c, s))))[0], s) for s in range(0, 16, 4)); print(f"   {nm.upper()} as edges turned in 16 steps about blue, first {n} frames, best of 4 starts: explained {best[0]:.3f}")
show("BREADTH 1", quads(1, S))
