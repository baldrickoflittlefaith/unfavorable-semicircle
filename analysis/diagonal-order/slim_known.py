"""Sixth addition (a).   slim_known.py > slim_known.txt"""
import numpy as np; from data import *; from lags import sweep, peaks, one
a, b = load("slim-3")[1950:], load("slim-0")[:5250]; P = np.concatenate([a, b]).mean(1); P -= P.mean(0); n = len(P)
for h, nm in ((0, "first/second half"), (1, "odd/even blocks")):
    o = sweep(P, 6000, 8., h, 0, n); E = [peaks(o[:, 0], w) for w in (1, 12)]; j = np.argsort(-E[0])[:3]; M = one(P, int(j[0]), 8., h, 0, n)[2][:3].T; print(nm, ", ".join(f"k {i}: E1 {E[0][i]:.3f} E12 {E[1][i]:.3f} (R {o[i,0]:.2f} N {o[i,1]:.2f})" for i in j), "| sizes", np.linalg.svd(M)[1].round(2), "turned over", np.linalg.det(M) < 0)
