"""U2b: width of the open rims against the number of passes.   nice PYTHON -B analysis/breadth-dither/passes.py > analysis/breadth-dither/passes.txt"""
import sys; sys.path.insert(0, "analysis/breadth-dither"); from levels import *
REF = p1(H0); F = family(); print("distance 1st, 10th, 50th of 100: BREADTH", gaps(label(H0, 0)))
for n in (4, 6, 7, 8, 9, 10, 12, 16, 20):
    g = []
    for pn, a in F:
        S = six(times(a, n)); H = np.where(H0 < 0, -1, S)
        if (S[:, 1:-1] == -2).mean() > .05 or max(abs(x - y) for x, y in zip(p1(H), REF)) >= .08: continue
        L = label(np.maximum(H, -1), 0)
        if (L == 0).mean() > .05 and (L == 2).mean() > .02: g.append(gaps(L))
    print(n, "passes:", len(g), "pictures; mean", np.mean(g, 0).round(1).tolist() if g else "-", "10th of 100, lowest and highest", (min(x[1] for x in g), max(x[1] for x in g)) if g else "-", flush=True)
