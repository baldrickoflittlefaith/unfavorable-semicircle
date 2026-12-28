"""E1: groups of 16 faces of POINT = one parent face; the parents on Remesh's grid.   nice PYTHON -B analysis/point-source/parents.py WORK START > analysis/point-source/parents.txt"""
import sys, time, warnings, numpy as np; warnings.simplefilter("ignore"); sys.path.insert(0, "analysis/remesh-order"); import rule; from scipy.spatial.transform import Rotation as Ro
S = sys.argv[1]; Q = np.load(S + "/Q.npy"); C = np.nanmean(Q.mean(1).reshape(-1, 16, 3), 1); n = np.isfinite(Q.mean(1)[:, 0]).reshape(-1, 16).sum(1); g = np.flatnonzero(n == 16); M = C[g]; b = g // 50 % 2; tr, te = np.flatnonzero(b == 0), np.flatnonzero(b == 1); Z = np.load(sys.argv[2]); r = np.random.default_rng(1)
put = lambda X, R, c, L, D: ((X - c) @ R / L + .5) * 2 ** D
def share(X, T, tol, wt=0): e, v = rule.chain(X, T, tol, wt, 0); return v / len(X), e
if __name__ == "__main__":
    print(len(C), "parents,", len(g), "whole;", (n == 0).sum(), "without any place")
    for D in (4, 5, 6, 7):
        t = time.time(); T = rule.rule("remesh", D); bst = None
        for st in range(3):
            R, c, L = Z["R6"], Z["c6"], float(Z["L6"]) * (.98, 1, 1.02)[st]; f = lambda R, c, L: share(put(M[tr], R, c, L, D), T, 1., 1)[0]; v = f(R, c, L); s = 1.
            for k in range(600):
                x = R @ Ro.from_rotvec(r.normal(0, .015 * s, 3) * (r.random(3) < .6)).as_matrix(), c + r.normal(0, 1.5 * s, 3) * (r.random(3) < .6), L * np.exp(r.normal(0, .01 * s) * (r.random() < .6)); u = f(*x)
                if u > v: v = u; R, c, L = x; s = min(s * 1.3, 2)
                else: s = max(s * .97, .01)
            if bst is None or v > bst[0]: bst = v, R, c, L
        v, R, c, L = bst; q = put(M, R, c, L, D); _, e = share(q, T, .75); out = lambda w, T: 1 - share(q[w], T, .75)[0]; riv = {k: round(float(out(te, rule.rule(k, D))), 4) for k in ("planes 021", "planes 210", "morton", "sweep")}; ee = np.stack(np.unravel_index(e.clip(0), (3,) + (2 ** D,) * 3), 1); d = (q - ee[:, 1:] - .5 * np.eye(3)[ee[:, 0]])[e >= 0]; k = ee[e >= 0, 0]
        print(f"depth {D}: a box {L / 2 ** D:.3f} levels, cube {L:.2f}, middle {c.round(2)}; left out: fitted half {out(tr, T):.4f}, test half {out(te, T):.4f}; rivals, test half {riv}; miss in boxes along the edge {np.sqrt(np.mean(d[np.arange(len(d)), k] ** 2)):.3f}, across {np.sqrt((np.mean(d ** 2) * 3 - np.mean(d[np.arange(len(d)), k] ** 2)) / 2):.3f}; first and last rank {T.ravel()[e[e >= 0][0]] / T.max():.3f} {T.ravel()[e[e >= 0][-1]] / T.max():.4f}; {time.time() - t:.0f} s", flush=True); np.savez(S + f"/par{D}.npz", R=R, c=c, L=L, e=e, g=g, q=q)
