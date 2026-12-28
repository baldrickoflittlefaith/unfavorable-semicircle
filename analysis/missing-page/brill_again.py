"""BRILL's numbers withheld and its gaps estimated from the colours, at the settings chosen on 23 December 2026. Prints how many are found and how well the videos are placed.
Run from the project folder: nice python3 -B analysis/missing-page/brill_again.py > analysis/missing-page/brill.txt"""
import sys; sys.path.insert(0, "analysis/layout")
from layout import *
T = load("analysis/layout/tab.npz"); b = np.flatnonzero(T["season"] == 99); b = b[np.argsort(T["num"][b])]; num = T["num"][b]; rgb = T["rgb"][b].astype(float)
true = num - np.arange(len(num)); tj, tk = gaps(true); a = np.repeat(tj, tk); print("videos", len(num), "| missing", true[-1], "at", len(tj), "places | first number", num[0], "last", num[-1])
naive = -true; print("with no gaps placed: within one pixel of the right place", f"{(abs(true) <= 1).mean():.1%}", "| furthest off", true[-1])
g, g0, c = align(rgb, 1000, 170, q=.004, K=3, KM=4, s2=noise(rgb, 997))
for name, h in (("first pass", g0), ("refined", g)):
    j, k = gaps(h); e = np.repeat(j, k); d = h - true; print(name, "| estimated", len(e), "at", len(j), "places | right place", f"{(d == 0).mean():.1%}", "within one", f"{(abs(d) <= 1).mean():.1%}", "furthest off", abs(d).max())
    for tol in (2, 5, 10, 25, 50):
        u = v = m = 0
        while u < len(a) and v < len(e):
            if abs(a[u] - e[v]) <= tol: m += 1; u += 1; v += 1
            elif a[u] < e[v]: u += 1
            else: v += 1
        print(f"   within {tol} positions: {m} of {len(a)} true gaps found ({m / len(a):.0%}); {len(e) - m} of {len(e)} placed gaps have no true one there")
def found(e, tol):
    u = v = m = 0
    while u < len(a) and v < len(e):
        if abs(a[u] - e[v]) <= tol: m += 1; u += 1; v += 1
        elif a[u] < e[v]: u += 1
        else: v += 1
    return m
e = np.repeat(*gaps(g)); n = len(num)
for tol in (5, 25): o = [found(np.sort((e + s) % n), tol) for s in range(200, n - 200, 97)]; print(f"chance, within {tol}: the refined list slid along the series to {len(o)} other positions finds {np.mean(o):.1f} on average, at most {max(o)}")
