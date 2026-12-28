"""Do LOCK's dark and bright runs come from the picture, or from a process along the video?  See plan.txt.
python3 -I runs.py analysis/lock-frames/electrojustin/lock_frame_summary.csv"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
E = np.loadtxt(sys.argv[1], delimiter=","); C = E[:, 1:4]
def split(C):
    m = np.array([[0.] * 3, [128.] * 3]); old = None
    while True:
        k = ((C[:, None] - m) ** 2).sum(2).argmin(1)
        if old is not None and (k == old).all(): return k, m
        old = k; m = np.array([C[k == j].mean(0) for j in (0, 1)])
X, means = split(C); print("their groups: dark", (X == 0).sum(), "bright", (X == 1).sum(), "(notebook: 42080, 7262)")
G = (((Q[:, None] - means) ** 2).sum(2).argmin(1)).reshape(250, 250)          # same rule on the posted picture
print("posted picture gives the same label:", (G.ravel()[PIX] == X).mean().round(5))
row, col = PIX // 250, PIX % 250; fold = row // 50
R = 15; Z = np.pad(G, R).astype(float)
def feats(keep):
    """lit neighbours: single pixels within 2, then counts in rings, for offsets (dy,dx) that `keep` allows"""
    out = []; ring = {}
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            if (dy or dx) and keep(dy, dx):
                v = Z[row + R + dy, col + R + dx]; r = max(abs(dy), abs(dx))
                if r <= 2: out.append(v)
                else:
                    k = next(i for i, m in enumerate((3, 4, 6, 9, 12, 15)) if r <= m); a = ring.setdefault(k, [0, 0]); a[0] = a[0] + v; a[1] += 1
    return np.array(out + [np.sqrt(a[0] / a[1]) for a in ring.values()] + [a[0] / a[1] for a in ring.values()]).T
def logit(F):
    F = np.c_[np.ones(len(F)), F]; o = np.zeros(N)
    for f in range(5):
        a = fold != f; A = F[a]; y = X[a]; w = np.zeros(F.shape[1]); I = np.eye(len(w)) * 1.; I[0, 0] = 0
        for _ in range(30):
            q = 1 / (1 + np.exp(-A @ w)); g = A.T @ (y - q) - I @ w; H = (A * (q * (1 - q))[:, None]).T @ A + I; s = np.linalg.solve(H, g); w += s
            if abs(s).max() < 1e-6: break
        o[~a] = 1 / (1 + np.exp(-F[~a] @ w))
    return np.clip(o, 1e-6, 1 - 1e-6)
def hmm(A, B, it=40):
    """trained by Baum-Welch on the other rows; forecast of each frame from the frames before it"""
    o = np.zeros(N)
    for f in range(5):
        a, b = A.copy(), B.copy(); S = [np.flatnonzero(fold == g) for g in range(5) if g != f]
        for _ in range(it):
            na = np.zeros_like(a); nb = np.zeros_like(b)
            for s in S:
                x = X[s]; n = len(x); al = np.empty((n, len(a))); be = np.empty_like(al); c = np.empty(n); v = np.full(len(a), 1 / len(a)); e = b.T[x]
                for i in range(n): v = v * e[i]; c[i] = v.sum(); v = v / c[i]; al[i] = v; v = v @ a
                v = np.ones(len(a)); be[-1] = v
                for i in range(n - 1, 0, -1): v = a @ (v * e[i]) / c[i]; be[i - 1] = v
                na += a * (al[:-1].T @ (be[1:] * e[1:] / c[1:, None])); g = al * be
                for j in (0, 1): nb[:, j] += g[x == j].sum(0)
            a = na / na.sum(1, keepdims=True); b = np.clip(nb / nb.sum(1, keepdims=True), 1e-9, 1)
        v = np.full(len(a), 1 / len(a))
        for i in np.flatnonzero(fold == f): o[i] = v @ b[:, 1]; v = v * b[:, X[i]]; v = (v / v.sum()) @ a
        if f == 0: print("  states: moves", a.round(3).tolist(), "chance of bright", b[:, 1].round(3).tolist(), flush=True)
    return np.clip(o, 1e-6, 1 - 1e-6)
def auc(q):
    r = np.empty(N); u, inv, cnt = np.unique(q, return_inverse=True, return_counts=True); r = (np.cumsum(cnt) - (cnt - 1) / 2)[inv]
    n1 = X.sum(); return (r[X == 1].sum() - n1 * (n1 + 1) / 2) / n1 / (N - n1)
bits = lambda q: -np.where(X == 1, np.log2(q), np.log2(1 - q))
lo = lambda q: np.log(q / (1 - q))
M = {}
M["a fixed rate"] = np.array([X[fold != f].mean() for f in range(5)])[fold]
M["b hidden Markov, 2 states"] = hmm(np.array([[.98, .02], [.1, .9]]), np.array([[.999, .001], [.5, .5]]))
M["c hidden Markov, 3 states"] = hmm(np.array([[.98, .01, .01], [.2, .4, .4], [.2, .4, .4]]), np.array([[.999, .001], [.5, .5], [.25, .75]]))
lag = np.array([np.r_[np.zeros(k), X[:-k]] for k in range(1, 25)]).T; M["d last 24 frames"] = logit(lag)
M["e rows above only"] = logit(feats(lambda y, x: y < 0))
FF = feats(lambda y, x: y < 0 or (y == 0 and x < 0)); M["f above and left"] = logit(FF)
M["g f plus both Markov forecasts"] = logit(np.c_[FF, lo(M["b hidden Markov, 2 states"]), lo(M["c hidden Markov, 3 states"])])
M["h above and below, not this row"] = logit(feats(lambda y, x: y != 0))
M["i all sides"] = logit(feats(lambda y, x: True))
base = bits(M["a fixed rate"]).mean(); blk = row // 10
def err(d): m = np.array([d[blk == b].sum() for b in range(25)]); return m.std(ddof=1) * 25 ** .5 / N
print("model | bits per frame | share explained | ranking score (0.5 is guessing)")
for k, q in M.items(): print(f"{k} | {bits(q).mean():.4f} | {1 - bits(q).mean() / base:.1%} | {auc(q):.4f}")
for a, b in (("c hidden Markov, 3 states", "e rows above only"), ("d last 24 frames", "e rows above only"), ("d last 24 frames", "f above and left"), ("f above and left", "g f plus both Markov forecasts")):
    d = bits(M[a]) - bits(M[b]); print(f"gain of [{b}] over [{a}]: {d.mean():+.5f} bits per frame, error {err(d):.5f}")
def stats(x):
    e = np.flatnonzero(np.diff(x)) + 1; b = np.r_[0, e, len(x)]; L = np.diff(b); v = x[b[:-1]]; d = L[v == 0]
    return [len(d), (d == 1).mean(), (d > 100).sum(), d.max(), np.sort(d)[-2], (L[v == 1] == 1).mean(), L[v == 1].max()]
rng = np.random.default_rng(1); q = M["h above and below, not this row"]; real = stats(X)
S = np.array([stats((rng.random(N) < q).astype(int)) for _ in range(1000)]); lohi = np.percentile(S, [.5, 50, 99.5], 0)
q2 = M["i all sides"]; S2 = np.array([stats((rng.random(N) < q2).astype(int)) for _ in range(1000)]); l2 = np.percentile(S2, [.5, 50, 99.5], 0)
print("runs: real | drawn from h: low, middle, high (99% range) | drawn from i")
for j, k in enumerate(("dark runs", "share of dark runs of 1", "dark runs over 100", "longest dark run", "second longest", "share of bright runs of 1", "longest bright run")): print(f"{k}: {real[j]:.3f} | {lohi[:, j].round(3)} | {l2[:, j].round(3)}")
print("likeness of lit/dark in the posted picture, by step")
def cc(A, B): return np.corrcoef(A.ravel(), B.ravel())[0, 1]
def like(G, dy, dx): h, w = G.shape; return cc(G[dy:, max(dx, 0):w + min(dx, 0)], G[:h - dy, max(-dx, 0):w - max(dx, 0)])
for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1), (0, 2), (2, 0), (0, 3), (3, 0), (0, 5), (5, 0)): print(f"  down {dy} across {dx}: {like(G, dy, dx):.4f}")
def diff(G): return np.array([like(G, 0, d) - like(G, d, 0) for d in (1, 2, 3)])
B = np.array([diff(G[:, :]) - diff(np.vstack([G[k * 25:(k + 1) * 25] for k in range(10) if k != j])) for j in range(10)]); se = ((B - B.mean(0)) ** 2).sum(0) ** .5 * (9 / 10) ** .5
print("across minus down, steps 1,2,3:", diff(G).round(4), "error", se.round(4))

