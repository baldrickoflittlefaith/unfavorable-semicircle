"""The two UFSC objects as clean point clouds, saved to WORK/{dual,locus1,locus}.npy.  usage: clouds.py WORK"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/ramps")
import numpy as np
W = sys.argv[1]
from solid import *
P = held([f"{SERIES}/dual-{i}.rgb" for i in range(10)], 2)
L = np.load(TMP + "/locus1.npy"); A = np.concatenate([load([f"{DATA}/locus-{i}.s2.rgb"]) for i in range(16)])
def clean(P, k=6):
    """drop black/white frames and stray points: keep 4-level cells that hold at least k points"""
    P = P[(P.max(1) > 12) & (P.min(1) < 243)]; c = np.floor(P / 4).astype(int) @ [1, 100, 10000]; u, i, n = np.unique(c, return_inverse=True, return_counts=True); return P[n[i] >= k]
for n, X in (("dual", P), ("locus1", L), ("locus", A)):
    Y = clean(X); np.save(f"{W}/{n}.npy", Y.astype("f4")); print(n, len(X), "->", len(Y), "range", Y.min(0).round(), Y.max(0).round(), "0.1-99.9%", np.percentile(Y, .1, 0).round(1), np.percentile(Y, 99.9, 0).round(1))
    for c in range(3): h = np.histogram(Y[:, c], 32, (0, 256))[0]; print("   ", "RGB"[c], (1000 * h / len(Y)).round().astype(int).tolist())
