"""RELOCK's ground under black with finer groups (test in CHECKS.txt). python3 analysis/under-black/relock.py SCANFOLDER REMAKEFOLDER SCRATCHFOLDER"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M
from table import rows, load
rng = np.random.default_rng(3)
def finer(g, L, name, truth=None):
    y = g[:, 1]; d = np.maximum(16 - y, 0); w = y < 16.5; c = np.clip(y, 16, 235); s = np.r_[0, np.cumsum(c)]; n = len(c); i = np.arange(n)
    mean = lambda a, b: (s[np.clip(b, 0, n)] - s[np.clip(a, 0, n)]) / np.maximum(np.clip(b, 0, n) - np.clip(a, 0, n), 1); five = lambda x: np.searchsorted(np.quantile(x[w], [.2, .4, .6, .8]), x)
    k = np.stack([c // 4, g[:, 3] // 2, g[:, 4] // 2, np.r_[c[:1], c[:-1]] // 8, five(mean(i - 10, i)), five(mean(i + 1, i + 11))], 1).astype(int); u = np.unique(k, axis=0, return_inverse=True)[1].ravel()
    r = np.where(w, d - (np.bincount(u, d * w) / np.maximum(np.bincount(u, w), 1))[u], 0); o = np.flatnonzero(w); o = o[np.argsort(u[o], kind="stable")]; q = []
    for _ in range(300): x = r.copy(); x[o] = r[o[np.lexsort((rng.random(len(o)), u[o]))]]; q.append(M.lagged(x, w, L)[0])
    v = M.lagged(r, w, L)[0]; print(f"{name}: {w.sum()} black frames, {len(np.unique(u[w]))} groups, share explained {1 - r[w].var() / d[w].var():.2f}, one row {v:.3f} (shuffled {np.mean(q):.3f}, z {(v - np.mean(q)) / np.std(q):.1f}); two rows {M.lagged(r, w, 2 * L)[0]:.3f}, three rows {M.lagged(r, w, 3 * L)[0]:.3f}, half a row {M.lagged(r, w, L / 2)[0]:.3f}, a row less 30 frames {M.lagged(r, w, L - 30)[0]:.3f}", flush=True); return r, w
r = [r for r in rows if r[1].startswith("RELOCK")][0]; g = load(sys.argv[1], r)["ground"]; x, w = finer(g, 197.368, "RELOCK"); finer(load(sys.argv[2], r)["ground"], 197.368, "its remake")
from plant import dots, drawing, encode, gray, R
from under import scan
W, H = 100, 150; n = W * H; P = drawing(W, H).ravel(); vis = np.kron(R.choice([16, 16, 16, 60, 130, 220], (H // 10, W // 10)), np.ones((10, 10), int)).ravel()
for d in (0, 1): finer(scan(encode("t3", dots(np.broadcast_to(np.where((vis == 16) & (P > 0), 16 - d, vis).astype(np.uint8)[:, None, None], (n, 50, 50)).copy()), gray(n), gray(n), 40, "chain"))["ground"], W, f"planted, {d} under black")
