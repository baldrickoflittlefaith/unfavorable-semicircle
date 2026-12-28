"""letters.py STRANDS.pkl PUB.pkl : the frame of the index and the error of a letter. Marks: CHECKS.txt, steps 1 and 2"""
import sys; from index import *
q = pickle.load(open(sys.argv[2], "rb")); st = pickle.load(open(sys.argv[1], "rb"))
KN = {w.encode(): "F" for w in FIELDS + ["FindInBlueprintManager"]}
for w in (b"EventGraph", b"(None)"): KN[w] = "F"
cnt = collections.Counter(x[5] for p in q for x in entries(p[1])); TEST = {w for w, c in cnt.items() if c > 200 and re.match(rb"(K2Node_|EdGraphSchema_K2|EdGraphNode_|Kismet\.AllClasses|GraphEditor\.)", w)}
def mis(h, c): d = h - h.mean(); g = np.clip(c @ d / (d @ d + 1e-9), .85, 1.18); b = np.clip(c.mean(1) - g * h.mean(), -8, 8); return np.sqrt(((g[:, None] * h + b[:, None] - c) ** 2).mean(1))
def named(h, D, lim=7):
    c = [w for w in D if len(w) == len(h)]
    if not c: return None
    e = mis(h, np.array([list(w) for w in c], float)); k = int(e.argmin()); nx = np.sort(e)[1] if len(c) > 1 else 99; return (c[k], float(e[k])) if e[k] < lim and nx > 1.3 * e[k] else None
W = 8; NF = 2 * W + 2; FULL = {}; CACHE = {}
def both(s): m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); return m, p
def feat(o):
    if id(o) in CACHE: return CACHE[id(o)]
    m, p = FULL[id(o)]; g = np.nan_to_num(m, nan=0.); n = len(o); F = np.zeros((n, NF))
    for k in range(-W, W + 1): i = p + 2 * np.arange(n) + k; F[:, k + W] = np.where((i >= 0) & (i < len(g)), g[np.clip(i, 0, len(g) - 1)], 0)
    F[:, -1] = o ** 2; F[~np.isfinite(o)] = np.nan; CACHE[id(o)] = F; return F
def around(o, a, n): F = feat(o); return np.array([F[i] if 0 <= i < len(F) else np.full(NF, np.nan) for i in range(a, a + n)])
def like(h, D, lim=.85):
    c = [w for w in D if len(w) == len(h)]
    if not c or h.std() < 1e-6: return None
    r = np.array([np.corrcoef(h, list(w))[0, 1] for w in c]); k = int(r.argmax()); g = np.std(list(c[k])) / h.std(); return (c[k], float(r[k])) if r[k] > lim and (len(c) == 1 or np.sort(r)[-2] < r[k] - .05) and 80 < g < 400 else None
def frame(o): return [(a, z, like(o[a:z], KN) if z - a >= 5 else None) for a, z in runs(o)]
def second(o, w): return [(a, z, named(read(o, w, a, z - a), KN, 9) if z - a >= 4 and np.isfinite(read(o, w, a, z - a)).all() else None) for a, z in runs(o)]
def fit(o, fr, prior=None, lam=.3):
    X = []; Y = []
    for a, z, k in fr:
        if k: X.append(around(o, a - 1, z - a + 2)); Y += [0, *k[0], 0]
    if not X: return prior
    X = np.concatenate(X); Y = np.array(Y, float); ok = np.isfinite(X).all(1); X = np.c_[X[ok], np.ones(ok.sum())]; Y = Y[ok]
    if prior is None: prior = np.r_[np.zeros(W), 120, np.zeros(NF - W)]
    R = np.diag(np.r_[np.full(NF, lam), .002]) * 60; return prior + np.linalg.solve(X.T @ X + R, X.T @ (Y - X @ prior))
def left_out(o, fr, prior):
    k = [x for x in fr if x[2]]; e = []
    if len(k) < 5: return 99., []
    for c in range(5):
        w = fit(o, [x for i, x in enumerate(k) if i % 5 != c], prior)
        for i, (a, z, t) in enumerate(k):
            if i % 5 == c: e.append(read(o, w, a, z - a) - np.array(list(t[0])))
    v = np.concatenate(e); return float(np.sqrt(np.nanmean(v ** 2))), e
def read(o, w, a, n): return around(o, a, n) @ w[:-1] + w[-1]
O = []
for s_ in st: m_, p_ = both(s_); o_ = m_[p_::2].copy(); FULL[id(o_)] = (m_, p_); O.append(o_)
FR = [frame(o) for o in O]; big = [n for n, f in enumerate(FR) if sum(k is not None for *_, k in f) > 25]; w0 = {n: fit(O[n], FR[n]) for n in big}
PR = [np.median([w0[n] for n in big if n in (3, 10, 25, 28, 29, 37, 38, 39)], 0), np.median([w0[n] for n in big if n not in (3, 10, 25, 28, 29, 37, 38, 39)], 0)]
def best(o, f): c = [left_out(o, f, p)[0] for p in PR]; return PR[int(np.argmin(c))]
for _ in range(3): PB = [best(o, f) for o, f in zip(O, FR)]; WT = [fit(o, f, p) for o, f, p in zip(O, FR, PB)]; FR = [second(o, w) for o, w in zip(O, WT)]
LO = [left_out(o, f, p) for o, f, p in zip(O, FR, PB)]
if __name__ == "__main__":
    print("kind of strand and error of field names left out:", {n: ("B" if PB[n] is PR[0] else "R", round(LO[n][0], 1)) for n in range(len(O)) if LO[n][0] < 99}); E = []; R0 = []
    for n, (o, f, w) in enumerate(zip(O, FR, WT)):
        for a, z, k in f:
            if k or z - a < 12: continue
            t = named(read(o, w, a, z - a), TEST, 12)
            if t: v = read(o, w, a, z - a) - np.array(list(t[0])); E.append((n, v)); R0.append(t[1])
    A = np.concatenate([e for _, e in E]); A = A[np.isfinite(A)]; print("known values not used in the fit:", len(E), "strings; error of a letter: middle size %.1f, root of the middle square %.1f, mean %.1f; before the filter %.1f" % (np.median(abs(A)), np.sqrt((A ** 2).mean()), A.mean(), np.median(R0)))
    print("share of letters right by themselves %.2f, off by up to 2: %.2f, up to 5: %.2f" % ((abs(A) < .5).mean(), (abs(A) < 2.5).mean(), (abs(A) < 5.5).mean()))
    d = collections.defaultdict(list); [d[n].append(np.sqrt(np.nanmean(v ** 2))) for n, v in E]; print("by strand", {n: round(float(np.median(v)), 1) for n, v in d.items()}); print("strings in all", sum(len(f) for f in FR), "| of 4 and more", sum(z - a > 3 for f in FR for a, z, _ in f), "| frame", sum(k is not None for f in FR for *_, k in f))
