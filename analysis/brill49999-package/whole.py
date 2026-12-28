"""Reads the right channel of BRILL 49999 from start to end at 2,400 values a second (filter learnt on the second package's export rows, forward copy) and looks for whole numbers of four bytes.
A negative number of four bytes is FF FF FF xx backwards, that is three high bytes at places 1, 2, 3 of a group of four. The place of the groups must stay the same as in the second package's tables as long as the same file runs.
usage, from the project folder:  B49999=WORK W=10 whole.py"""
import sys, numpy as np
sys.argv = ["x"]; sys.dont_write_bytecode = True; sys.path.insert(0, "analysis/brill49999-package")
from chain import *
a = np.memmap(S + "a.f32", "<f4").reshape(-1, 2)[:, 1]; est.x = np.array(a, float); X = feats(623, 0); K = np.array(list(KNOWN)); A = X.reshape(623, 68, -1)[40:580][:, K].reshape(-1, X.shape[1]); y = np.tile([KNOWN[c] for c in K], 540); A = np.c_[A, np.ones(len(A))]; G = A.T @ A; m = len(G) - 1; G[:m, :m] += np.eye(m) * len(A) * 9e-6; w = np.linalg.solve(G, A.T @ y)
B0 = F0 + 623 * 68; first = -int(B0) + 60; first -= first % 4; N = int(len(a) / sr * 2400 - B0) - 80; o = []
for k in range(first, N, 20000): n = (B0 + np.arange(k, min(k + 20000, N))).astype(float); o.append(taps(n)[:, H - W:H + W + 1] @ w[:-1] + w[-1])
v = np.concatenate(o).astype("f4"); np.savez(S + "whole.npz", v=v, first=first, B0=B0); T = lambda i: (i + first + B0) / 2400
print("place 0 = first byte after the export table, %.4f s; 2 s pieces: time, share of groups of three high bytes that start at place 1, 2, 3, 0 of four (number)" % (B0 / 2400))
hi = v > 170; lo = v < 90
for k in range(0, len(v) - 4800, 4800):
    h = hi[k:k + 4800]; l = v[k:k + 4800]; j = np.flatnonzero(h[:-3] & h[1:-2] & h[2:-1]); j = j[(j > 1)]; j = j[np.r_[True, np.diff(j) > 2][:len(j)]]; c = np.bincount((j + k) % 4, minlength=4) if len(j) else np.zeros(4, int)
    print("%d:%04.1f %4d %4d %4d %4d" % (T(k) // 60, T(k) % 60, c[1], c[2], c[3], c[0]), end="   " if (k // 4800) % 4 != 3 else "\n")
