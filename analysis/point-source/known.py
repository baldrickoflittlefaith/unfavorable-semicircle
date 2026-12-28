"""H1: lists of ours with known steps through the same reading as POINT.   nice PYTHON -B analysis/point-source/known.py WORK > analysis/point-source/known.txt"""
import sys, resource, numpy as np; resource.setrlimit(resource.RLIMIT_AS, (2_900_000_000,) * 2); S = sys.argv[1]; sys.path[:0] = ["analysis/point-source"]; import surface as su, state as st
Z = np.load(S + "/par5.npz"); R, c, L = Z["R"], Z["c"], float(Z["L"]); full0 = np.isfinite(np.load(S + "/Q.npy")).reshape(-1, 16, 12).all((1, 2)); K = np.load(S + "/control.npz"); A = np.array([[.299, .587, .114], [-.168736, -.331264, .5], [.5, -.418688, -.081312]]) * np.array([219, 224, 224])[:, None] / 255
def videos(x): return np.round(np.linalg.solve(A, np.round(A @ np.round(x).reshape(-1, 3).T)).T).reshape(x.shape)
def spread(G, F, M, full):
    k = M >= 0; k[k] = full[M[k]]; d = np.nanmean(G, (1, 2))[M[k]] - F[k, 1:4] - .5 * np.eye(3)[F[k, 0]]; a = np.take_along_axis(d, F[k, :1], 1)[:, 0]; return f"miss along the edge {np.sqrt((a ** 2).mean()):.3f}, across {np.sqrt(((d ** 2).sum(1) - a ** 2).mean() / 2):.3f} boxes"
def solve(X, full, it):
    G = (((X - c) @ R / L + .5) * 32).reshape(-1, 16, 4, 3); G[~full] = np.nan; su.whole = full; su.N = len(G); su.mid = np.nanmean(G, (1, 2)); w = np.nansum(np.cross(G[:, :, 2] - G[:, :, 0], G[:, :, 3] - G[:, :, 1]), 1); su.nor = w / np.linalg.norm(w, axis=1)[:, None]; e, _ = su.solve(); sg = np.sign(su.nor[np.arange(len(G)), e[:, 0].clip(0)]); s = st.fit(su.mid, su.nor, full, e, sg, 3, it); F, M, v = st.match(s, su.mid, su.nor, full); return s, spread(G, F, M, full), len(F)
Q = np.load(S + "/Q.npy"); s = np.load(S + "/state.npy"); G = (((Q - c) @ R / L + .5) * 32).reshape(-1, 16, 4, 3); F, M, _ = st.match(s, np.nanmean(G, (1, 2)), su.nor.copy(), full0); print("POINT:", spread(G, F, M, full0), flush=True)
truth = None
for nm in "dbc":
    lo, hi = K[nm + "box"]; q = (K[nm] - (lo + hi) / 2) / ((hi - lo).max() / .9); full = np.ones(len(q) // 16, bool); full[np.random.default_rng(1).choice(len(full), 17 * len(full) // 2667, False)] = False
    x = q @ R.T * L + c; x = videos(x); s, m, n = solve(x, full, 2500)
    if truth is None:
        g = ((q.reshape(-1, 16, 4, 3).mean((1, 2)) + .5) * 32); truth = None
    print(f"OURS, {dict(d='Blocks', b='Smooth', c='Sharp')[nm]}: {m}; faces {n} of {len(full)}", flush=True); np.save(S + f"/known-{nm}.npy", s)
a = {k: np.load(S + f"/known-{k}.npy") for k in "dbc"}; print("the three modes have the same true state; read states that differ: Blocks/Smooth", (a["d"] != a["b"]).sum(), "Blocks/Sharp", (a["d"] != a["c"]).sum(), "full", a["d"].sum())
