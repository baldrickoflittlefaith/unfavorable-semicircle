"""The statistics P1 to P5 and G1 of CHECKS.txt, the same for BREADTH and for every candidate."""
import numpy as np
from scipy.ndimage import uniform_filter
H0 = np.load("analysis/breadth-hidden/source-hues.npz")["H"].astype(int)
RGB = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1], [0, 0, 0], [0, 0, 0]])
LAG = (1, 2, 3, 4, 8)
def states(a):
    """whole-number picture (rows, columns, 3) -> state 0 to 6; -2 = the channels differ by more than one step (another hue than the six)"""
    a = a.astype(int); lo, hi = a.min(2), a.max(2); mid = a.sum(2) - lo - hi; up = (a == hi[..., None]) @ np.array([1, 2, 4]); t = np.array([6, 0, 2, 1, 4, 5, 3, 6])[up]
    return np.where((mid != lo) & (mid != hi), -2, t)
def spoil(S, rng, wrong=.05):
    """as BREADTH is read: same unread pixels, 5% wrong readings"""
    S = S.copy(); k = rng.random(S.shape) < wrong; S[k] = rng.integers(0, 7, k.sum()); S[S < 0] = -1; S[H0 < 0] = -1; return S
def agree(a, b): o = (a >= 0) & (b >= 0); return float((a[o] == b[o]).mean())
def p1(H): return [agree(H[:, :-d], H[:, d:]) for d in LAG] + [agree(H[:-d], H[d:]) for d in LAG]
D = np.array([[min(np.abs(RGB[a] - RGB[b]).sum(), np.abs(1 - RGB[a] - RGB[b]).sum() if a == 6 else 9, np.abs(RGB[a] - 1 + RGB[b]).sum() if b == 6 else 9) for b in range(7)] for a in range(7)])
def table(a, b): o = (a >= 0) & (b >= 0); T = np.zeros((7, 7)); np.add.at(T, (a[o], b[o]), 1); return T
def p2(H):
    f = np.bincount(H[H >= 0], minlength=7) / (H >= 0).sum(); E = np.outer(f, f); E[np.eye(7, dtype=bool)] = 0; e = E[D == 1].sum() / E.sum(); r = []
    for a, b in ((H[:, :-1], H[:, 1:]), (H[:-1], H[1:])): T = table(a, b); T[np.eye(7, dtype=bool)] = 0; r.append(float(T[D == 1].sum() / T.sum() / e))
    return r
def p3(H):
    out = {}
    for ax, nm in ((1, "columns"), (0, "rows")):
        for m in (2, 4, 8):
            w = []
            for half in (H[:, :512], H[:, 512:]):
                b = [half[i:i + 16, j:j + 64] for i in range(0, 128, 16) for j in range(0, 512, 64)]; X = np.array([[[(q[tuple(slice(c, None, m) if k == ax else slice(None) for k in (0, 1))] == s).sum() / max((q[tuple(slice(c, None, m) if k == ax else slice(None) for k in (0, 1))] >= 0).sum(), 1) for c in range(m)] for s in range(7)] for q in b]); X = X - X.mean(2, keepdims=True); w.append(float(np.max(np.abs(X.mean(0)) / (X.std(0, ddof=1) / np.sqrt(len(X)) + 1e-9))))
            out[f"{nm} mod {m}"] = min(w)
    return out
def p4(H):
    r = {}; ok = H >= 0
    for nm, v in (("red", np.isin(H, (0, 1, 5))), ("green", np.isin(H, (1, 2, 3))), ("blue", np.isin(H, (3, 4, 5))), ("unchanged", H == 6)):
        v = np.where(ok, v - v[ok].mean(), 0.); 
        for ax, n in ((0, 128), (1, 1024)):
            s = (np.abs(np.fft.rfft(v, axis=ax)) ** 2).mean(1 - ax)
            for p in (2, 3, 4, 8): i = round(n / p); near = [j for j in range(i - 9, i + 10) if 0 < j < len(s) and abs(j - i) > 1]; r[f"{nm}, {p} {'rows' if ax == 0 else 'columns'}"] = float(s[i] / np.median(s[near]))
    return r
def share(v, ok): n = uniform_filter(ok.astype(float), (5, 9)) * 45; return uniform_filter((v & ok).astype(float), (5, 9)) * 45, n
def p5(H):
    ok = H >= 0; r = []
    for v in (np.isin(H, (0, 1, 5)), H == 6): s, n = share(v, ok); k = n > 24.5; r.append(float((s[k] < .5).mean()))
    return r
def fit(H, ref):
    """(all marks met?, distance used to name the nearest picture, numbers)"""
    a, b, z = p1(H), p2(H), p5(H); A, B, Z = ref; g = p3(H); grid = max(g.values()) > 5
    ok = [max(abs(x - y) for x, y in zip(a, A)) < .08, all(.75 < x / y < 1.25 for x, y in zip(b, B)), not grid, all(.5 < (x + 1e-9) / (y + 1e-9) < 2 for x, y in zip(z, Z))]
    return ok, max(abs(x - y) for x, y in zip(a, A)), a, b, z, max(g.values())
