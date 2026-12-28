"""Test 3c: MOTH's course with the start phase held at 0, or the exponent at 4. Run: python3 -B moth_turn3.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
x = load(V["MOTH 0 WebM"], 6900.0, 679); S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - .4928
def best(par, starts, names):
    R = []
    for s in starts:
        p = np.array(s, float)
        for _ in range(3): p = minimize(lambda q: -score(S[0], course(t, *par(q))), p, method="Nelder-Mead", options=dict(initial_simplex=[p] + [p + d for d in np.diag(np.maximum(np.abs(p) * .06, .02))], maxiter=800, xatol=1e-4, fatol=1e-6)).x
        c = par(p); R.append((score(S[0], course(t, *c)), score(S[1], course(t, *c)), c))
    r = max(R, key=lambda a: a[0]); F, t0, D, sh = r[2]; print(f"{names}: left {r[0]:.2f}, right {r[1]:.2f} dB; F {F:.6f}, turn {t0:.2f} s, depth {D:.1f}, exponent {sh:.2f}, start phase {(180 - 360 * F * t0) % 360:.1f}"); return r[2]
cl = lambda a, b, c: float(np.clip(a, b, c)); Z = [362.]
free4 = best(lambda q: (cl(q[0], .0003, .003), q[1], cl(q[2], 1, 255), cl(q[3], .01, 8)), [(.0013, 362, 104, 1.5), (.0012, 362, 130, 2), (.0014, 362, 100, 1.2)], "all free")
best(lambda q: (.5 / q[0], q[0], cl(q[1], 1, 255), cl(q[2], .01, 8)), [(362, 104, 1.5), (362, 100, 1.2), (361, 90, 1)], "start phase 0")
best(lambda q: (cl(q[0], .0003, .003), q[1], cl(q[2], 1, 255), 4.), [(f, 362, d) for f in (.0008, .001, .0013, .0016, .002, .0025) for d in (60, 120, 220)], "exponent 4, turn near 362 s")
best(lambda q: (.001, q[0], cl(q[1], 1, 255), cl(q[2], .01, 8)), [(362, 104, 1.5), (362, 200, 2), (362, 250, 3)], "F 0.001")
L = notch(course(t, *free4))[:, 0]; print("first line of the free course, Hz, every 50 s:", [round(float(np.interp(a, t, L)), 1) for a in range(5, 675, 50)])
