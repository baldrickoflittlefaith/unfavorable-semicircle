"""Chosen AFTER seeing runs.txt.  Turn the posted picture on its side: if the runs come from the picture, reading down the
columns must behave like reading along the rows.  Also: does a wider view of the picture remove the Markov model's small gain?
python3 -I sideways.py REACH rows|columns        REACH = how many pixels away the neighbour model may look (15 as in runs.py, or 40)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
means = np.array([[7.49721958, 7.39270437, 7.54315589], [94.48278711, 93.71770862, 93.02561278]])   # from the notebook
G0 = ((Q[:, None] - means) ** 2).sum(2).argmin(1).reshape(250, 250); R = int(sys.argv[1])
def study(G, name):
    X = G.ravel(); n = len(X); row, col = np.divmod(np.arange(n), 250); fold = row // 50; Z = np.pad(G, R).astype(float)
    single, ring = [], {}
    for dy in range(-R, 1):
        for dx in range(-R, R + 1):
            if dy < 0 or dx < 0:
                v = Z[row + R + dy, col + R + dx]; r = max(-dy, abs(dx))
                if r <= 2: single.append(v)
                else: k = next(i for i, m in enumerate((3, 4, 6, 9, 12, 15, 20, 28, 40)) if r <= m); a = ring.setdefault(k, [0, 0]); a[0] = a[0] + v; a[1] += 1
    F = np.array(single + [np.sqrt(a[0] / a[1]) for a in ring.values()] + [a[0] / a[1] for a in ring.values()]).T
    def logit(F):
        F = np.c_[np.ones(n), F]; o = np.zeros(n)
        for f in range(5):
            a = fold != f; A = F[a]; y = X[a]; w = np.zeros(F.shape[1]); I = np.eye(len(w)); I[0, 0] = 0
            for _ in range(30):
                q = 1 / (1 + np.exp(-A @ w)); s = np.linalg.solve((A * (q * (1 - q))[:, None]).T @ A + I, A.T @ (y - q) - I @ w); w += s
                if abs(s).max() < 1e-6: break
            o[~a] = 1 / (1 + np.exp(-F[~a] @ w))
        return np.clip(o, 1e-6, 1 - 1e-6)
    def hmm(A, B, it=40):
        o = np.zeros(n)
        for f in range(5):
            a, b = A.copy(), B.copy(); S = [np.flatnonzero(fold == g) for g in range(5) if g != f]; K = len(a)
            for _ in range(it):
                na = np.zeros_like(a); nb = np.zeros_like(b)
                for s in S:
                    x = X[s]; m = len(x); al = np.empty((m, K)); be = np.ones((m, K)); c = np.empty(m); v = np.full(K, 1 / K); e = b.T[x]
                    for i in range(m): v = v * e[i]; c[i] = v.sum(); v = v / c[i]; al[i] = v; v = v @ a
                    v = np.ones(K)
                    for i in range(m - 1, 0, -1): v = a @ (v * e[i]) / c[i]; be[i - 1] = v
                    na += a * (al[:-1].T @ (be[1:] * e[1:] / c[1:, None])); g = al * be
                    for j in (0, 1): nb[:, j] += g[x == j].sum(0)
                a = na / na.sum(1, keepdims=True); b = np.clip(nb / nb.sum(1, keepdims=True), 1e-9, 1)
            v = np.full(K, 1 / K)
            for i in np.flatnonzero(fold == f): o[i] = v @ b[:, 1]; v = v * b[:, X[i]]; v = (v / v.sum()) @ a
        return np.clip(o, 1e-6, 1 - 1e-6)
    bits = lambda q: -np.where(X == 1, np.log2(q), np.log2(1 - q)).mean(); lo = lambda q: np.log(q / (1 - q)); each = lambda q: -np.where(X == 1, np.log2(q), np.log2(1 - q))
    h2 = hmm(np.array([[.98, .02], [.1, .9]]), np.array([[.999, .001], [.5, .5]])); h3 = hmm(np.array([[.98, .01, .01], [.2, .4, .4], [.2, .4, .4]]), np.array([[.999, .001], [.5, .5], [.25, .75]]))
    f = logit(F); g = logit(np.c_[F, lo(h2), lo(h3)])
    e = np.flatnonzero(np.diff(X)) + 1; b = np.r_[0, e, n]; L = np.diff(b); v = X[b[:-1]]; d = L[v == 0]
    print(f" {name}: Markov 2 states {bits(h2):.4f}, 3 states {bits(h3):.4f}, neighbours already drawn {bits(f):.4f}, plus Markov {bits(g):.4f} (gain {bits(f) - bits(g):+.4f}) | dark runs {len(d)}, of 1 {(d == 1).mean():.3f}, over 100 {(d > 100).sum()}, longest three {np.sort(d)[-3:][::-1].tolist()}, longest bright {L[v == 1].max()}", flush=True)
    z = each(f) - each(g); t = np.array([z[row // 10 == q].sum() for q in range(25)]); print(f"  gain error {t.std(ddof=1) * 5 / n:.4f}; part of the gain from pixels with nothing lit within reach {z[F[:,:].sum(1) == 0].sum() / n:+.4f}, from the rest {z[F.sum(1) > 0].sum() / n:+.4f}")
study(G0 if sys.argv[2] == "rows" else G0.T.copy(), f"reach {R}, " + sys.argv[2])
rows = np.flatnonzero(G0.any(1)); print(f" bright pixels appear in rows {rows[0]} to {rows[-1]} and columns {np.flatnonzero(G0.any(0))[0]} to {np.flatnonzero(G0.any(0))[-1]}; frames before the first bright row: {(PIX < rows[0] * 250).sum()}")

