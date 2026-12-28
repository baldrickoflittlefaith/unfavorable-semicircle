"""G: sharpened or not, by a random forest.   nice PY -B analysis/sharpened/classify.py FOLDERS_WITH_PHOTOGRAPHS > analysis/sharpened/classify.txt"""
from patterns import *
from sklearn.ensemble import RandomForestClassifier as RF
def runs(b, v):
    "share of pixels of value v in level one-pixel-wide runs of 5 or more"
    m = (b[1:-1] == v) & (b[:-2] != v) & (b[2:] != v); n = 0
    for r in m: d = np.diff(np.r_[0, r.astype(int), 0]); l = np.flatnonzero(d < 0) - np.flatnonzero(d > 0); n += l[l >= 5].sum()
    return n / m.size
def feat(b): q = b[:-1, :-1]; ch = ((q == b[1:, 1:]) & (q != b[1:, :-1]) & (q != b[:-1, 1:])).mean(); return np.r_[hist(b), runs(b, 1), runs(b, 0), runs(b.T, 1), runs(b.T, 0), ch, b.mean()]
SH = ("9/-1", "5/-1", "unsharp")
def tests2(size):
    r = np.random.default_rng(7); T = []; i = 0
    for n, c in sources(size):
        L = [("9/-1", one(c, I3 + o8, k)) for k in (3, 4, 6, 8, 10, 15, 20, 30)] + [("5/-1", one(c, I3 + o4, k)) for k in (3, 4, 6, 8, 10, 15, 20, 30)] + [("unsharp", un(c, s, m, k)) for s in (1, 2) for m in (1, 3) for k in (3, 6, 10)]
        N = lambda s: 128 + 60 * (lambda z: (z - z.mean()) / z.std())(gf(r.normal(size=c.shape), s)) + (c - c.mean()) * .5
        L += [("not", x) for x in (c, c + r.normal(0, 60, c.shape), c + r.normal(0, 25, c.shape), one(c, o8, 1), one(c, o4, 1), dither(np.repeat(c[..., None], 3, 2))[..., 0], np.where(c > (np.tile(B4, (99, 99))[:size, :size] + .5) * 16, 255, 0), np.where(r.random(c.shape) < c / 255, 255, 0), N((0, 1)), N((0, 3)), N((1, 0)), N((3, 0)), N(.6), N(1))]
        for g, a in L:
            b = a[3:-3, 3:-3] >= 128
            if not .1 <= b.mean() <= .9: continue
            T.append((n, g, feat(b))); i += g != "not"
            if g != "not" and i % 4 == 0: T.append((n, "not", feat(r.permutation(b, axis=(i // 4) % 2))))
    return T
forest = lambda: RF(300, class_weight="balanced", random_state=1, n_jobs=1, min_samples_leaf=2)
def check(T, title):
    n = np.array([t[0] for t in T]); g = np.array([t[1] for t in T]); X = np.array([t[2] for t in T]); P = np.zeros((len(T), 4))
    for s in dict.fromkeys(n): P[n == s] = forest().fit(X[n != s], g[n != s]).predict_proba(X[n == s])
    f = forest().fit(X, g); C = list(f.classes_); no = C.index("not"); sh = 1 - P[:, no]; t = g != "not"; w = [i for i in range(4) if i != no]; name = np.array(C)[w][P[:, w].argmax(1)]
    print(f"{title}: test pictures {len(T)}, not sharpened {(~t).sum()} | sharpened called sharpened (0.5) {(sh[t] >= .5).mean():.3f}, not sharpened called not {(sh[~t] < .5).mean():.3f} | at 0.9: found {(sh[t] >= .9).mean():.3f}, false {(sh[~t] >= .9).mean():.3f} | right filter named {(name[t] == g[t]).mean():.3f}", flush=True); return f, C
if __name__ == "__main__":
    f, C = check(tests2(128), "128 x 128"); A, _ = real()["LOYAL"]; v = A.reshape(-1, 3); v = np.r_[v[2:], v[:2]].reshape(256, 256, 3); rng = np.random.default_rng(1); sc = lambda b, f=f: f.predict_proba([feat(b)])[0]
    for q, (y, x) in dict(zip(("top left", "top right", "bottom left", "bottom right"), ((0, 0), (0, 128), (128, 0), (128, 128)))).items():
        Q = v[y + 3:y + 125, x + 3:x + 125]
        for t, U in (("", Q), (", rows shuffled", rng.permutation(Q, axis=0)), (", columns shuffled", rng.permutation(Q, axis=1))):
            p = np.array([sc(U[..., c] >= 128) for c in range(3)]); s = 1 - p[:, C.index("not")]; print(f"LOYAL {q}{t} | sharpened, red green blue {s.round(2).tolist()} | " + ", ".join(f"{k} {z:.2f}" for k, z in zip(C, p.mean(0))) + f" | one-pixel runs of 5+: {np.mean([feat(U[..., c] >= 128)[512:516].sum() for c in range(3)]):.3f}", flush=True)
    f2, C = check(tests2(70), "64 x 64")
    for n, (a, m) in real().items():
        if m.mean() < .999: print(n, "| lost pixels"); continue
        if n == "LOYAL": a = v
        S = [feat(z >= 128) for y in range(0, a.shape[0] - 63, 64) for x in range(0, a.shape[1] - 63, 64) for c in range(3) for z in [a[y:y + 64, x:x + 64, c]] if ((z <= 25) | (z >= 230)).mean() >= .8 and .1 <= (z >= 128).mean() <= .9]
        if len(S) < 2: print(n, "| windows measured", len(S)); continue
        s = 1 - f2.predict_proba(S)[:, C.index("not")]; print(f"{n} | windows x channels measured {len(s)} | 0.9 or more {(s >= .9).sum()} | middle {np.median(s):.2f} | {'REPORTED' if (s >= .9).mean() >= .5 else 'no'}", flush=True)
