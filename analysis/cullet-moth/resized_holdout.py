"""Check 3's best place carried to the rows before and after it, nothing refitted. nice python -B analysis/cullet-moth/resized_holdout.py > analysis/cullet-moth/resized_holdout.txt
W, stretch and start are the best line of resized.txt for CULLET (all its best five are this one place, in different columns)."""
from search import *
W, s, base = 891., -0.399, 21982.641; SS = np.exp(np.arange(np.log(.125), np.log(8), .04)); s = -SS[np.abs(SS - abs(s)).argmin()]
U = moth_uv()[::3]; X = steps("CULLET"); P = X[: len(X) // 192 * 192].reshape(-1, 192, 3); cx = ((np.arange(8) + .5) / 8 * 192).astype(int); f = lambda n: U[(base + np.floor(abs(s) * n + 1e-9) * W).astype(np.int64) % len(U)]
for r0 in np.linspace(0, len(P) - 113, 4).astype(int):
    for c in cx:
        rows = lambda n: r0 + 112 - n; n = np.arange(113.); y = P[rows(n).astype(int), c]; A = np.c_[f(n), np.ones(113)]; k = np.linalg.lstsq(A, y, rcond=None)[0]; r2 = 1 - ((A @ k - y) ** 2).sum() / ((y - y.mean(0)) ** 2).sum()
        if r2 < .5: continue
        e = []
        for m in (np.arange(-113., 0), np.arange(113., 226)):
            q = rows(m).astype(int); g = (q >= 0) & (q < len(P))
            if g.sum() < 57: continue
            y2 = P[q[g], c]; e.append((int(q[g].min()), int(q[g].max()), round(float(1 - ((np.c_[f(m[g]), np.ones(g.sum())] @ k - y2) ** 2).sum() / ((y2 - y2.mean(0)) ** 2).sum()), 2)))
        print("rows %d-%d, column %d: R2 %.3f where found | neighbouring rows, explained: %s" % (r0, r0 + 112, c, r2, e))
