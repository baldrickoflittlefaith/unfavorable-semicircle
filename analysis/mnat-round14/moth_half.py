"""Test 3e: the first half of the sweep by itself, and the whole as a course mirrored at a free moment. Run with scipy: python -B moth_half.py [plant]"""
import sys, numpy as np
sys.path.insert(0, "analysis/mnat-round14"); from moth_turn import *
def score(S, c, each=False):
    L = notch(c); M = np.sqrt(L[:, 1:] * L[:, :-1]); x = np.arange(len(S))[:, None]
    def at(P): j = P / (SR / W); a = np.minimum(j.astype(int), S.shape[1] - 2); r = j - a; return S[x, a] * (1 - r) + S[x, a + 1] * r
    ok = (L[:, 1:] - L[:, :-1] > 5 * SR / W) & (L[:, :-1] > 100) & (L[:, 1:] < 12000); n = np.maximum(ok.sum(1), 1); s = np.where(ok, at(M) - (at(L[:, 1:]) + at(L[:, :-1])) / 2, 0).sum(1) / n; s = np.where(ok.sum(1) >= 2, s, 0); return s if each else s.mean()
def wave(t, F, ph, D, sh): g = np.expm1((1 + np.cos(2 * np.pi * F * t + np.radians(ph))) / 2 * sh) / np.expm1(sh); G = 1 - g * D / 255; return (1 - G) / (1 + G)
def free(A, B): g = np.exp(np.linspace(np.log(.001), np.log(1), 700)); a = np.stack([score(A, np.full(len(A), c), True) for c in g]); j = a.argmax(0); b = np.stack([score(B, np.full(len(A), c), True) for c in g]); return a.max(0).mean(), b[j, np.arange(len(A))].mean()
cl = np.clip
def best(A, B, fun, starts, step, name, fr):
    R = []
    for s in starts:
        p = np.array(s, float)
        for _ in range(3): p = minimize(lambda q: -score(A, fun(q)), p, method="Nelder-Mead", options=dict(initial_simplex=[p] + [p + d for d in np.diag(step)], maxiter=700, xatol=1e-3, fatol=1e-6)).x
        R.append((score(A, fun(p)), score(B, fun(p)), p))
    r = max(R, key=lambda a: a[0]); print(f"  {name}: left {r[0]:.2f}, right {r[1]:.2f} dB ({r[1] / fr:.0%} of free); " + ", ".join(f"{v:.3f}" for v in r[2]), flush=True); return r[2]
def go(x, off, name):
    S = [spec(x[:, k]) for k in (0, 1)]; t = (np.arange(len(S[0])) + .5) * STEP * (W // 2) / SR + W / 4 / SR - off
    for lab, m, tt in (("first half, 0 to 358 s", t < 358, t), ("second half read backwards from its end", t > 366, None)):
        A, B = S[0][m], S[1][m]; tt = t[m] if tt is not None else 723.8 - t[m]; fr = free(A, B); print(f"{name}, {lab}: free settings left {fr[0]:.2f}, right {fr[1]:.2f}. Numbers: rounds in 1,000 s, start phase, depth" + ("" if tt is None else ""))
        for sh in (4., 1.5, 2., 3., 6.): best(A, B, lambda q: wave(tt, cl(q[0], .2, 4) / 1000, q[1], cl(q[2], 1, 255), sh), [(f, p, d) for f in (.8, 1.05, 1.4) for p in (0, 25) for d in (70, 110)], (.1, 8, 15), f"exponent {sh}", fr[1])
    fr = free(*S); print(f"{name}, whole: free settings left {fr[0]:.2f}, right {fr[1]:.2f}")
    best(*S, lambda q: wave(362 - np.abs(t - q[3]) + 0, cl(q[0], .2, 4) / 1000, q[1], cl(q[2], 1, 255), 4.), [(f, 0, 100, T) for f in (.9, 1.05) for T in (358, 365)], (.1, 8, 15, 2), "(ii) exponent 4, mirrored: rounds in 1,000 s, phase 362 s before the turn, depth, turn", fr[1])
    best(*S, lambda q: wave(t, cl(q[0], .2, 4) / 1000, q[1], cl(q[2], 1, 255), cl(q[3], .01, 8)), [(1.3, 11, 104, 1.5), (1.38, 0, 95, 1.6), (1.0, 45, 200, 2), (1.0, 50, 200, 4)], (.1, 8, 15, .4), "(i) one wave: rounds in 1,000 s, phase, depth, exponent", fr[1])
if __name__ == "__main__": go(load(V["MOTH 0 WebM"], 6900.0, 679), .4928, "MOTH 0")
