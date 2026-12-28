"""P3, P4: POINT's places on Remesh's grid.   nice PYTHON -B analysis/blender-steps/point_grid.py WORK > analysis/blender-steps/point_grid.txt"""
import sys, time; sys.path[:0] = ["analysis/blender-steps"]; import point_tree as pt; from point_tree import *
P = pt.P; n = len(P); SGL = 3.
sys.path.insert(0, "analysis/remesh-order"); import rule
def put(R, c, L, D, X=P): return ((X - c) @ R / L + .5) * 2 ** D
def score(q, T, tol, wt=1): e, v = rule.chain(q, T, tol, wt, 0); return v / len(q), e
def fitg(T, D, R, c, L, w, it, r, tol=1.):
    f = lambda R, c, L: score(put(R, c, L, D)[w], T, tol)[0]; v = f(R, c, L); s = 1.
    for k in range(it):
        x = R @ Ro.from_rotvec(r.normal(0, .02 * s, 3) * (r.random(3) < .6)).as_matrix(), c + r.normal(0, 2 * s, 3) * (r.random(3) < .6), L * np.exp(r.normal(0, .015 * s)); u = f(*x)
        if u > v: v = u; R, c, L = x; s = min(s * 1.3, 2)
        else: s = max(s * .97, .03)
    return v, R, c, L
if __name__ == "__main__":
    S = sys.argv[1]; r = np.random.default_rng(4); b = np.arange(n) // 100 % 2; tr, te = np.flatnonzero(b == 0), np.flatnonzero(b == 1); sh = np.lexsort((r.random(n), np.arange(n) // 64)); f0 = max((tf.whole(X, np.random.default_rng(s), 6000, 1, 500, 900) for s in range(2)), key=lambda x: x[0]); print("start: side", f0[3] * K, "middle", f0[2] * K, flush=True); out = {}
    for D in (4, 5, 6, 7):
        t = time.time(); T = rule.rule("remesh", D); o = max((fitg(T, D, f0[1], f0[2] * K, float(np.mean(f0[3])) * K * z, tr, 250, r) for z in (.97, 1., 1.03)), key=lambda x: x[0]); v, R, c, L = fitg(T, D, *o[1:], tr, 400, r); q = put(R, c, L, D); g = lambda T, w, q=q: (score(q[w], T, 1., 0)[1] >= 0).mean(); _, e = score(q, T, 1., 1); ee = np.stack(np.unravel_index(e.clip(0), (3,) + (2 ** D,) * 3), 1); pos = ee[:, 1:] + .5 * np.eye(3)[ee[:, 0]]; d = ((q - pos) * L / 2 ** D)[e >= 0]
        riv = {nm: round(float(g(rule.rule(nm, D), te)), 3) for nm in ("planes 021", "planes 210", "morton", "sweep")}; print(f"depth {D}: fit {v:.3f}; placed within one box: fitted half {g(T, tr):.4f}, test half {g(T, te):.4f}; miss a direction {np.sqrt((d ** 2).mean()):.2f} levels; a box {L / 2 ** D:.2f} levels, cube {L:.1f}, middle {c.round(1)}; rivals, test half {riv}, shuffled in 64 {g(T, te, q[sh]):.3f}; {time.time() - t:.0f} s", flush=True); out |= {f"R{D}": R, f"c{D}": c, f"L{D}": L, f"e{D}": e}
    np.savez(S + "/pointgrid.npz", **out)
