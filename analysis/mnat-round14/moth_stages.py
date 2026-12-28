"""Test 3h: how many stages, with one course for the whole sound? Run with scipy: python -B moth_stages.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); import moth_half as H; from moth_half import *
x = load(V["MOTH 0 WebM"], 6900.0, 679); S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - .4928
for st in range(6, 34, 2):
    ta = np.tan((2 * np.arange(1, st // 2 + 1) - 1) * np.pi / 2 / st); H.notch = lambda c: np.arctan(np.outer(c, ta)) * SR / np.pi; R = []; f = lambda q: wave(q[3] - np.abs(t - q[3]), cl(q[0], .2, 4) / 1000, q[1], cl(q[2], 1, 255), 4.)
    for d in (60, 96, 140, 200):
        p = np.array([1.0, 0, d, 361.8])
        for _ in range(2): p = minimize(lambda q: -score(S[0], f(q)), p, method="Nelder-Mead", options=dict(initial_simplex=[p] + [p + d for d in np.diag([.08, 8, 15, .5])], maxiter=250, xatol=1e-3, fatol=1e-5)).x
        R.append((score(S[0], f(p)), score(S[1], f(p)), p))
    r = max(R, key=lambda a: a[0]); print(f"{st} stages: left {r[0]:.2f}, right {r[1]:.2f} dB; " + ", ".join(f"{v:.2f}" for v in r[2]), flush=True)
