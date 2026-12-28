"""Test 3l: which loop explains the whole spectrum? Run with scipy: python -B moth_loop2.py"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); import moth_loop as M; from moth_loop import *
fg = np.geomspace(100, 15000, 1500); ug = np.pi * fg / SR; tg = np.tan(ug); C2 = np.exp(np.linspace(np.log(.002), np.log(.6), 900))
def norm(A): A = A - A.mean(1, keepdims=True); return A / np.sqrt((A ** 2).sum(1, keepdims=True) + 1e-9)
def flat(S): return norm(np.array([np.interp(fg, F[1:-1], s) for s in S]))
def compare(A, B, name):
    A, B = flat(A), flat(B); n = len(A); P = {}; J = {}
    for d in (0, 1, 2, 3):
        for N in range(2, 41):
            ph = 2 * N * np.arctan(tg[None] / C2[:, None]) + 2 * d * ug
            for s in (1, -1): m = norm(-10 * np.log10(1.36 - 1.2 * s * np.cos(ph))); a = m @ A.T; j = a.argmax(0); P[N, d, s] = (m @ B.T)[j, np.arange(n)]; J[N, d, s] = C2[j]
    K = sorted(P, key=lambda k: -P[k].mean()); top = np.max(list(P.values()), 0); print(f"{name}: " + "; ".join(f"{k[0]} stages, {k[1]} late, {'+' if k[2] > 0 else '-'} {P[k].mean():.3f}" for k in K[:6])); W = [list(P)[i] for i in np.array(list(P.values())).argmax(0)]
    print("   best moment by moment:", {k: W.count(k) for k in sorted(set(W), key=lambda k: -W.count(k))}); return P, J, top, K
if __name__ == "__main__":
    cs = np.exp(np.linspace(np.log(.005), np.log(.25), 12))
    for i, (N, d) in enumerate(((10, 0), (12, 1), (24, 1))): compare(*loop_plant(N, d, cs, i + 1), f"planted {N} stages, {d} late")
    x = load(V["MOTH 0 WebM"], 6900.0, 679); T = np.arange(5, 671, 18.); S = [np.array([spectrum(x[int((t + .4928 - 2) * SR):int((t + .4928 + 2) * SR), k]) for t in T]) for k in (0, 1)]
    P, J, top, K = compare(*S, "MOTH 0"); k = (24, 1, 1); print("24 stages, 1 late, +:", round(P[k].mean(), 3), "place", K.index(k) + 1, "; moments where it is best or within 0.02 of the best:", int((P[k] > top - .02).sum()), "of", len(T)); print("   likeness by moment:", [(int(t), round(float(v), 2), round(float(c), 4)) for t, v, c in zip(T, P[k], J[k])])
    for q in ((24, 0, 1), (24, 2, 1), (23, 1, 1), (25, 1, 1), (22, 1, 1), (12, 1, 1), (10, 0, 1), (8, 0, 1)): print("   ", q, round(P[q].mean(), 3))
