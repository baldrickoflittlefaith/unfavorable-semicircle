"""2 of CHECKS.txt: which cell of E fits BRINE, BREADTH and CLEAN? nice PYTHON -B analysis/frame-rule/scan.py > analysis/frame-rule/scan.txt"""
from core import *
R = np.random.default_rng(3); Q = B22()
def show(t, c, v, good, period=None):
    o = np.argsort(-v)[:4]; i = c.index(good); print(f"   {t}: best " + ", ".join(f"{float(c[j]):.3f} ({v[j]:.4f})" for j in o) + f" | cell of 2.1 is {float(good):.3f} ({v[i]:.4f}), place {int((v > v[i]).sum()) + 1} of {len(c)}, middle {np.median(v):.4f}" + ("" if period is None else f", equal lists apart from the start every {period} cells"), flush=True)
def boot(xs, ks1, ks2, W, B=400):
    """range of V(rule) - V(other), groups of 10 rows drawn again"""
    out = []
    for x, k1, k2 in zip(xs, ks1, ks2):
        P = [(x[a], x[b], k[a] // (10 * W)) for k in (k1[:len(x)], k2[:len(x)]) for a, b in [pairs(k[:len(x)], W)]]
        for g in range(P[0][2].max() + 1): out.append([(p[0][p[2] == g], p[1][p[2] == g]) for p in P])
    def mom(a, b): a, b = a.astype(float), b.astype(float); return np.array([np.full(3, len(a)), a.sum(0), b.sum(0), (a * a).sum(0), (b * b).sum(0), (a * b).sum(0)])
    M = np.array([[mom(*q) for q in g] for g in out]); f = lambda m: ((m[5] - m[1] * m[2] / m[0]) / np.sqrt((m[3] - m[1] ** 2 / m[0]) * (m[4] - m[2] ** 2 / m[0]))).mean()
    d = [f(s[0]) - f(s[1]) for s in (M[R.integers(len(M), size=len(M))].sum(0) for _ in range(B))]; m = M.sum(0); return f(m[0]) - f(m[1]), np.percentile(d, 2.5), np.percentile(d, 97.5), len(M)
def rand_loss(n, F):
    """as many losses, one at a random place in each period"""
    F = Fr(F); a = F / 30; p, q = a.numerator, a.denominator; k = []; b = 0
    while len(k) < n: k += (b + np.sort(R.permutation(p)[:q])).tolist(); b += p
    return np.array(k[:n])
def moved(n, F, good, m):
    """the losses of the rule, m frames later (or earlier)"""
    k = place(n + 20, F, good); return np.r_[np.arange(m), k[:n - m] + m] if m > 0 else k[-m:n - m] + m
def today(n, F): return np.floor((np.arange(n) + .5) * float(Fr(F)) / 30).astype(int)
def last(n, F, half):
    """fps filter: of the pictures that fall on one place the last is kept; half = 1/2 near, 0 down, 1 up"""
    F = Fr(F); a = 30 / F; k = np.arange(int(n / a) + 50); t = (k * a.numerator * 2 + int(2 * half) * a.denominator) // (2 * a.denominator); j = np.flatnonzero(np.diff(t) > 0); return j[:n]
def video(name, xs, F, W, groups, period):
    c = cells(F, 0, 3.2); good = cell_of(OLD, F); print(f"{name}, {F} to 30, row {W}")
    for t, s in groups.items(): v = scan([xs[i] for i in s], F, W)[1]; show("V, " + t, c, v, good, period); keep = v if t == "all" else None
    P = lambda f: [f(len(x)) for x in xs]; rule = P(lambda n: place(n, F, good)); v0 = V(xs, rule, W); print(f"   V of the old rule {v0:.4f}. Others, less that:")
    for t, f in {"today's placement, floor((n + 0.5) F / 30)": lambda n: today(n, F), "nearest place, first kept (E = 0.5)": lambda n: place(n, F, cell_of(Fr(1, 2), F)), "today's ffmpeg, no lateness": lambda n: place(n, F, cell_of(NEW(F), F)), "fps filter, near": lambda n: last(n, F, .5), "fps filter, down": lambda n: last(n, F, 0), "fps filter, up": lambda n: last(n, F, 1)}.items(): print(f"      {t}: {V(xs, P(f), W) - v0:+.4f}")
    ev = [V(xs, P(lambda n: np.floor(np.arange(n) * float(Fr(F)) / 30 + p + 1e-9).astype(int)), W) - v0 for p in np.arange(0, 1, .02)]; print(f"      even spreading, best of 50 starts: {max(ev):+.4f}, middle {np.median(ev):+.4f}")
    for m in (1, 3, 5, 10): print(f"      losses moved by {m} frames: " + ", ".join(f"{V(xs, P(lambda n: moved(n, F, good, s)), W) - v0:+.4f}" for s in (-m, m)))
    r = [V(xs, P(lambda n: rand_loss(n, F)), W) - v0 for _ in range(20)]; print(f"      losses at random, 20 times: {np.mean(r):+.4f}, best {max(r):+.4f}")
    i = c.index(good); near = [j for j in range(len(c)) if (j - i) % period]; j = max(near, key=lambda j: keep[j]); b = boot(xs, rule, P(lambda n: place(n, F, c[j])), W); print(f"   old rule against the next different cell {float(c[j]):.3f}: {b[0]:+.4f}, 95% range {b[1]:+.4f} to {b[2]:+.4f} ({b[3]} groups of 10 rows)", flush=True)
br = [rd(f"brine/{i}") for i in range(16)]; G = {"even videos (training)": range(0, 16, 2), "odd videos (test)": range(1, 16, 2), "all": range(16)}
video("BRINE", br, "111/2", 1000, G, 20); c = cells("111/2", 0, 3.2); d = -np.array([[D(x, place(len(x), "111/2", e), Q, 10000 * i).mean() for e in c] for i, x in enumerate(br)])
for t, s in G.items(): show("D (minus the mean log distance), " + t, c, d[list(s)].mean(0), cell_of(OLD, "111/2"))
print("   best cell of each video by D:", [round(float(c[j]), 3) for j in d.argmax(1)])
cl = [rd(f"series/clean-{i}") for i in range(8)]; print("CLEAN: frames 0 and 1, largest difference:", [float(np.abs(x[0] - x[1]).max()) for x in cl]); c1 = [x[1:] for x in cl]
G = {"even videos (training)": range(0, 8, 2), "odd videos (test)": range(1, 8, 2), "all": range(8)}; video("CLEAN, first frame taken off", c1, "31", 512, G, 30)
print(f"   the rival that one late film causes both, E = 1.797, cell {float(cell_of(Fr(1797, 1000), '31')):.3f}: V {V(c1, [place(len(x), '31', cell_of(Fr(1797, 1000), '31')) for x in c1], 512):.4f}")
bd = [rd(f"series/breadth-{i}") for i in range(2)]; video("BREADTH", bd, "34", 96, {"video 0 (training)": [0], "video 1 (test)": [1], "all": [0, 1]}, 15)
c = cells("34", 0, 3.2); q = []
for x in bd:
    e = np.abs(np.diff(x, axis=0)).max(1) <= 1; row = []
    for E in c: k = place(len(x), "34", E); w = (k[:-1] % 6 == 2) & (k[1:] == k[:-1] + 1); row.append((e[w].mean() - e[~w].mean(), e[:200][w[:200]].mean() - e[:200][~w[:200]].mean()))
    q.append(row)
q = np.array(q)
for i in (0, 1): show(f"Q, video {i}, all frames", c, q[i, :, 0], cell_of(OLD, "34")); show(f"Q, video {i}, first 200 frames", c, q[i, :, 1], cell_of(OLD, "34"))
