"""Test 3g: the course with a free rate of samples and other numbers of stages. Run with scipy: python -B moth_rate.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); import moth_half as H; from moth_half import *
x = load(V["MOTH 0 WebM"], 6900.0, 679); S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - .4928; fr = free(*S)[1]
for st in (24, 22, 20):
    ta = np.tan((2 * np.arange(1, st // 2 + 1) - 1) * np.pi / 2 / st); R = []
    def sc(A, q): H.notch = lambda c: np.arctan(np.outer(c, ta)) * abs(q[4]) * 1e4 / np.pi; return score(A, wave(q[3] - np.abs(t - q[3]), cl(q[0], .2, 4) / 1000, q[1], cl(q[2], 1, 255), 4.))
    for r in ((2.5, 4.41, 4.8, 9.6) if st == 24 else (4.41, 4.8)):
        p = np.array([1.0, 0, 96 * 4.41 / r * (1.04 if r > 4.5 else 1), 361.8, r])
        for _ in range(3): p = minimize(lambda q: -sc(S[0], q), p, method="Nelder-Mead", options=dict(initial_simplex=[p] + [p + d for d in np.diag([.03, 4, 6, .5, .25])], maxiter=700, xatol=1e-4, fatol=1e-6)).x
        R.append((sc(S[0], p), sc(S[1], p), p))
    r = max(R, key=lambda a: a[0]); print(f"{st} stages: left {r[0]:.2f}, right {r[1]:.2f} dB ({r[1] / fr:.0%} of free with 24 stages); rounds in 1,000 s {r[2][0]:.4f}, phase {r[2][1]:.2f}, depth {r[2][2]:.2f}, turn {r[2][3]:.3f} s, rate {abs(r[2][4]) * 1e4:.0f}", flush=True)
    if st == 24:
        for tq in (2, 60, 120, 200, 280, 330, 355): i = np.abs(t - tq) < 6; q = r[2]; sc(S[1], q); c = wave(q[3] - np.abs(t - q[3]), q[0] / 1000, q[1], q[2], 4.); v = score(S[1], c, True)[i].mean(); print(f"    near {tq} s: {v:.2f} dB", end="")
        print()
