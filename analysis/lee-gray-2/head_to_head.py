#!/usr/bin/env python3
"""LEE: the areas without color, upright rectangles against upright ellipses. Marks in CHECKS.txt. From the project folder:
  python3 -B analysis/lee-gray-2/head_to_head.py build|gate rect|ellipse|slant|noise FIRST LAST     made masks, one line each
LEE's own classes are not fitted, because the gate failed. Needs numpy, scipy, Pillow; no network. Reuses the first test's program, analysis/lee-gray/lee_gray.py."""
import sys
import numpy as np
from scipy import fft
from scipy.ndimage import uniform_filter
sys.path.insert(0, "analysis/lee-gray")
from lee_gray import N, X, Y, made, noisy, prepare

G, KMAX = 6, 16
SIZES = (6, 8, 12, 16, 22, 30, 42, 58, 80, 128)
H, P = N // 2, N                     # coarse search on sums of 2 x 2 pixels, in a frame twice as large


def inside(kind, b, yy, xx):
    y0, y1, x0, x1 = b
    if kind == "rect": return (yy >= y0) & (yy < y1) & (xx >= x0) & (xx < x1)
    return ((xx + .5 - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2 + ((yy + .5 - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** 2 <= 1


def table(kind):
    q, k = [], []
    yy, xx = np.mgrid[:H, :H]
    for h in SIZES:
        for w in SIZES:
            a = np.zeros((P, P), np.float32); a[:H, :H] = inside(kind, (0, h // 2, 0, w // 2), yy, xx)
            q.append((h, w)); k.append(np.conj(fft.rfft2(a)))
    return q, np.array(k)


TABLE = {}


def total(kind, g, b):
    y0, y1, x0, x1 = b
    a, c, d, e = max(y0, 0), min(y1, N), max(x0, 0), min(x1, N)
    if a >= c or d >= e: return 0
    z = g[a:c, d:e]
    return z.sum() if kind == "rect" else z[inside(kind, b, Y[a:c, d:e], X[a:c, d:e])].sum()


def climb(kind, g, b):
    s = total(kind, g, b)
    for st in (8, 4, 2, 1):
        go = True
        while go:
            go = False; top = None
            for m in ((-1, 0, 0, 0), (1, 0, 0, 0), (0, -1, 0, 0), (0, 1, 0, 0), (0, 0, -1, 0), (0, 0, 1, 0), (0, 0, 0, -1), (0, 0, 0, 1),
                      (1, 1, 0, 0), (-1, -1, 0, 0), (0, 0, 1, 1), (0, 0, -1, -1)):
                q = tuple(int(u + st * v) for u, v in zip(b, m))
                if q[1] - q[0] < 3 or q[3] - q[2] < 3 or q[1] - q[0] > 160 or q[3] - q[2] > 160: continue
                t = total(kind, g, q)
                if t > s: s, top = t, q
            if top: b, go = top, True
    return s, b


def search(kind, g):
    if kind not in TABLE: TABLE[kind] = table(kind)
    q, k = TABLE[kind]
    a = np.zeros((P, P), np.float32); a[:H, :H] = g.reshape(H, 2, H, 2).sum((1, 3))
    r = fft.irfft2(fft.rfft2(a)[None] * k, s=(P, P))
    f = r.reshape(len(q), -1); i = f.argmax(1); v = f[np.arange(len(q)), i]; best = (0, None)
    for j in np.argsort(-v)[:12]:
        y, x = divmod(int(i[j]), P); y -= P * (y >= H); x -= P * (x >= H); h, w = q[j]
        best = max(best, climb(kind, g, (2 * y, 2 * y + h, 2 * x, 2 * x + w)), key=lambda t: t[0])
    return best


def paint(kind, base, R):
    m = np.full((N, N), base)
    for v, b in R: m[inside(kind, b, Y, X)] = v
    return m


def gain(kind, w, base, R, i, v):
    u = paint(kind, base, R[:i]); seen = np.ones((N, N), bool)
    for _, b in R[i + 1:]: seen &= ~inside(kind, b, Y, X)
    return np.where(seen & (u != v), w * v, 0)


def fit(kind, w):
    """the list of shapes after every added shape"""
    base = 1 if w.sum() > 0 else -1; R, steps = [], [[]]
    while len(R) < KMAX:
        found = [(*search(kind, gain(kind, w, base, R, len(R), v)), v) for v in (1, -1)]
        s, b, v = max(found, key=lambda t: t[0])
        if s < G: break
        R = R + [(v, b)]
        for sweep in range(4):
            old = list(R)
            for i in range(len(R)):
                v, b = R[i]; g = gain(kind, w, base, R, i, v); o = climb(kind, g, b)
                if sweep == 0: o = max(o, search(kind, g), key=lambda t: t[0])       # also looked for afresh, once
                R[i] = (v, o[1])
            if R == old: break
        steps.append(list(R))
    return base, steps


def gathered(miss, dec):
    n, t = miss.sum(), dec.sum()
    pairs = lambda q: (q * (np.rint(uniform_filter(q.astype(float), 7, mode="constant") * 49) - 1))[q].sum()
    e = pairs(dec) * n * (n - 1) / (t * (t - 1))
    return pairs(miss) / e if e else 0.


def measure(c, seed=0):
    q = np.flatnonzero(c); p = np.random.default_rng([seed, 12]).permutation(q); part = np.array_split(p, 5)
    sc, ks = [], []
    for j, te in enumerate(part):
        tr = np.concatenate(part[:j] + part[j + 1:])
        w = np.zeros(N * N, int); w[tr] = c.ravel()[tr]; F = {k: fit(k, w.reshape(N, N)) for k in ("rect", "ellipse")}
        K = min(len(F[k][1]) for k in F) - 1; ks.append(K)
        sc.append([(paint(k, F[k][0], F[k][1][K]).ravel()[te] == c.ravel()[te]).mean() for k in F])
    F = {k: fit(k, c) for k in ("rect", "ellipse")}; n = {k: len(F[k][1]) - 1 for k in F}; K = min(n.values())
    r = dict(rect=float(np.mean(sc, 0)[0]), ellipse=float(np.mean(sc, 0)[1]), folds=ks, K=K, ends=list(n.values()))
    r["D"] = r["rect"] - r["ellipse"]
    M = {k: paint(k, F[k][0], F[k][1][K]) * c < 0 for k in F}
    r["miss"] = [int(M[k].sum()) for k in M]; r["C"] = [float(gathered(M[k], c != 0)) for k in M]
    return r, {k: (F[k][0], F[k][1][K]) for k in F}, M


def slanted(rng):
    while True:
        m = np.full((N, N), -1)
        for i in range(rng.integers(4, 11)):
            w, h = rng.integers(6, 49), rng.integers(12, 129); cx, cy = rng.uniform(0, N, 2); a = np.deg2rad(rng.uniform(15, 75))
            u, v = X + .5 - cx, Y + .5 - cy
            m[(abs(u * np.cos(a) + v * np.sin(a)) <= w / 2) & (abs(v * np.cos(a) - u * np.sin(a)) <= h / 2)] = 1 if i % 2 == 0 else -1
        if .25 <= (m > 0).mean() <= .75: return m


def mask(stage, kind, i):
    """build: rectangles, ellipses and noise are the first test's own masks (its seeds); gate: new seeds"""
    tag = {"rect": 1, "ellipse": 2, "noise": 3, "slant": 5}[kind]
    rng = np.random.default_rng([tag, i] if stage == "build" else [20261226, 2, tag, i])
    return slanted(rng) if kind == "slant" else made(kind, rng), rng


def line(name, i, r):
    print(name, i, f"rect {r['rect']:.4f} ellipse {r['ellipse']:.4f} D {r['D']:+.4f} C {r['C'][0]:.2f} {r['C'][1]:.2f} K {r['K']} ends {r['ends'][0]} {r['ends'][1]} misses {r['miss'][0]} {r['miss'][1]}", flush=True)


if __name__ == "__main__":
    stage = sys.argv[1]
    c = prepare()[3]
    if stage in ("build", "gate"):
        dec = c != 0; del c          # only the places are used here
        for i in range(int(sys.argv[3]), int(sys.argv[4])):
            m, rng = mask(stage, sys.argv[2], i); line(sys.argv[2], i, measure(noisy(m, dec, rng))[0])
