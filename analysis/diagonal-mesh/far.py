"""LOOK: DIAGONAL's far partners.   WORK=... PYTHON -B analysis/diagonal-mesh/far.py"""
import os, sys, numpy as np; sys.path.insert(0, "analysis/diagonal-mesh"); from partners import pairs, T4; W = os.environ["WORK"]
X = np.load(f"{W}/yuv-diagonal.npy").reshape(-1, 3, 3); Z = X / T4; _, g, i, l, ((x, y), (u, v)) = pairs(X, 3.5); d = np.stack([np.abs(Z[:, j] - Z[:, (j + 1) % 3]).max(1) for j in range(3)], 1).min(1)
def same3(x, y): return (np.abs(X[g[x], (i[x] + 2) % 3] - X[g[y], (i[y] + 2) % 3]) <= T4).all(1)
for nm, a, b in (("opposite", x, y), ("same way", u, v)):
    s = same3(a, b); f = g[b] - g[a] > 60; w = np.minimum(d[g[a]], d[g[b]]) >= 2; print(nm, "near", (~f).sum(), "far", f.sum(), "| groups with every side at least 2 units: third corner equal, near", round(float(s[~f & w].mean()), 2), "of", (~f & w).sum(), "far", round(float(s[f & w].mean()), 2), "of", (f & w).sum())
    o = np.where(f & w)[0]; o = o[np.argsort(g[a[o]])]; print("   ", [(int(g[a[k]]), int(g[b[k]]), "ABC"[i[a[k]]] + "ABC"[i[b[k]]], "all" if s[k] else "side") for k in o][:170])
