"""Check 7: does the step to the next triangle depend on the place in a block?   beat.py"""
import numpy as np; from data import *
def beat(T, t=3., K=600):
    P = T.mean(1); q = (L(np.diff(P, axis=0)) < t).astype(float); w = np.convolve(q, np.ones(301) / 301, "same"); x = q - w; x -= x.mean(); n = len(x); i = np.arange(n); s2 = x.var(); z = np.zeros(K + 1)
    for m in range(2, K + 1): c = np.bincount(i % m, minlength=m); v = (np.bincount(i % m, x, m) ** 2 / c).sum() / s2; z[m] = (v - (m - 1)) / np.sqrt(2 * (m - 1))
    return z
c = raw("one-offs/cullet"); c = c[:len(c) // 6 * 6].reshape(-1, 6, 3)[:14700, :3]
for k, T in [("DIAGONAL", load("diagonal")), ("CULLET, first three corners", c)] + [("OURS " + k, load("v-" + k)) for k in ("remesh2", "remesh", "cubes", "ico", "metaball", "rings2", "decimate")] + [(f"SLIM {v}", load(f"slim-{v}")) for v in range(4)]:
    z = beat(T, 8. if k[:4] == "SLIM" else 3.); o = np.argsort(-z)[:5]; print(f"{k:28s} highest", ", ".join(f"{m}: {z[m]:.1f}" for m in o), "| 2, 3, 4, 8, 16, 32, 64:", " ".join(f"{z[m]:.1f}" for m in (2, 3, 4, 8, 16, 32, 64)), flush=True)
