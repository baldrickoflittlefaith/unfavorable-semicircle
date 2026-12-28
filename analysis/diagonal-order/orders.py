"""Checks 2b (sweep, halves) and 4 (nearness by lag).   orders.py NAME..."""
import sys, numpy as np; from data import *
def sweep(P): i = np.arange(len(P)); X = np.c_[P, np.ones(len(P))]; r = i - X @ np.linalg.lstsq(X, i, rcond=None)[0]; return 1 - r.var() / i.var()
def plane(P, y, it=12):
    """share on the right side of the best plane (logistic, few Newton steps), classes weighted alike"""
    X = np.c_[(P - P.mean(0)) / P.std(), np.ones(len(P))]; w = np.where(y, .5 / y.mean(), .5 / (1 - y.mean())); b = np.zeros(4)
    for _ in range(it): p = 1 / (1 + np.exp(-np.clip(X @ b, -30, 30))); h = X * (w * p * (1 - p))[:, None]; b += np.linalg.solve(X.T @ h + 1e-2 * np.eye(4), X.T @ (w * (y - p)) - 1e-2 * b)
    g = (X @ b > 0) == y; return (w * g).sum() / w.sum()
def halves(P):
    n = len(P); m = np.linspace(.15, .85, 57) * n; h = [plane(P, np.arange(n) < q) for q in m]; j = int(np.argmax(h)); return h[j], int(m[j])
if __name__ == "__main__":
    r = np.random.default_rng(2)
    for name in sys.argv[1:]:
        T = load(name); rd = None
        for nm, P in [(name, T.mean(1))] + [(f"  its runs of {q} shuffled", runs(T, q, r).mean(1)) for q in ((1024, 64) if name in ("diagonal", "v-remesh", "slim-0") else ())]:
            h, m = halves(P); a, b = halves(P[:m]), halves(P[m:]); n = len(P); rd = np.median(L(P[r.integers(0, n, 20000)] - P[r.integers(0, n, 20000)])); D = [np.median(L(P[k:] - P[:-k])) / rd for k in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096)]; s = L(np.diff(P, axis=0))
            print(f"{nm:28s} SWEEP {sweep(P):.3f} | HALVES {h:.3f} at {m/n:.2f}, then {a[0]:.3f} and {b[0]:.3f} | steps over 1/6 of the random distance {(s > rd/6).mean():.3f}, over 1/3 {(s > rd/3).mean():.3f} | D(1, 2, 4 ... 4096)", " ".join(f"{x:.2f}" for x in D), flush=True)
