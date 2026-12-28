"""D2: the faces of POINT on Remesh's grid at several depths.   nice PYTHON -B analysis/point-source/grid.py WORK START > analysis/point-source/grid.txt   (START: pointgrid.npz of analysis/blender-steps, used as first guess only)"""
import sys, time, numpy as np; sys.path.insert(0, "analysis/remesh-order"); import rule; from scipy.spatial.transform import Rotation as Ro
S = sys.argv[1]; Q = np.load(S + "/Q.npy"); M = Q.mean(1); g = np.flatnonzero(np.isfinite(M[:, 0])); M = M[g]; b = g // 100 % 2; tr, te = np.flatnonzero(b == 0), np.flatnonzero(b == 1); Z = np.load(sys.argv[2]); r = np.random.default_rng(1)
put = lambda X, R, c, L, D: ((X - c) @ R / L + .5) * 2 ** D
def share(X, T, tol, wt=0): e, v = rule.chain(X, T, tol, wt, 0); return v / len(X), e
if __name__ == "__main__":
    for D in (6, 7, 8):
        t = time.time(); T = rule.rule("remesh", D); R, c, L = Z["R6"], Z["c6"], float(Z["L6"]); w = tr[(tr // 50) % 4 == 0]; f = lambda R, c, L, w, tol=1.: share(put(M[w], R, c, L, D), T, tol, 1)[0]; v = f(R, c, L, w); s = 1.
        for k in range(500):
            if k == 300: w = tr; v = f(R, c, L, w); s = .2
            x = R @ Ro.from_rotvec(r.normal(0, .01 * s, 3) * (r.random(3) < .6)).as_matrix(), c + r.normal(0, 1.2 * s, 3) * (r.random(3) < .6), L * np.exp(r.normal(0, .008 * s) * (r.random() < .6)); u = f(*x, w)
            if u > v: v = u; R, c, L = x; s = min(s * 1.3, 2)
            else: s = max(s * .97, .01)
        q = put(M, R, c, L, D); _, e = share(q, T, .75); ts = lambda T, q=q: 1 - share(q[te], T, .75)[0]; riv = {n: round(float(ts(rule.rule(n, D))), 4) for n in ("planes 021", "planes 210", "morton", "sweep")}
        print(f"depth {D}: a box {L / 2 ** D:.3f} levels, cube {L:.2f}, middle {c.round(2)}; left out: fitted half {1 - share(q[tr], T, .75)[0]:.4f}, test half {ts(T):.4f}; rivals, test half {riv}; {time.time() - t:.0f} s", flush=True); np.savez(S + f"/grid{D}.npz", R=R, c=c, L=L, e=e, g=g)
