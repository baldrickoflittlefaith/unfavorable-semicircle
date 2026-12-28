"""Question 2: how sharp the outlines are, how many pixel lines an edge has at 0 and at 45 degrees, and which filters give that.   ... filter.py PICTURE"""
from common import *
from scipy.ndimage import rotate, minimum_filter, maximum_filter, median_filter, convolve
from collections import Counter
f = open(OUT + "filter.txt", "w")
def say(*a): print(*a); print(*a, file=f)
SQ = np.ones((3, 3)); PL = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]); ab = np.abs
def shift(I, a, b): return np.roll(I, (-a, -b), (0, 1))
F = {
 "one-sided difference, larger of the two": lambda I: np.maximum(ab(I - shift(I, 1, 0)), ab(I - shift(I, 0, 1))),
 "one-sided difference, sum of the two": lambda I: ab(I - shift(I, 1, 0)) + ab(I - shift(I, 0, 1)),
 "central difference": lambda I: np.hypot(shift(I, 1, 0) - shift(I, -1, 0), shift(I, 0, 1) - shift(I, 0, -1)) / 2,
 "Roberts": lambda I: ab(I - shift(I, 1, 1)) + ab(shift(I, 0, 1) - shift(I, 1, 0)),
 "Sobel": lambda I: np.hypot(convolve(I, np.outer([1, 2, 1], [1, 0, -1]), mode="wrap"), convolve(I, np.outer([1, 0, -1], [1, 2, 1]), mode="wrap")) / 4,
 "Laplace, 4 neighbours, positive part": lambda I: np.maximum(convolve(I, 5 * np.eye(3) * [0, 1, 0] - PL, mode="wrap"), 0),
 "Laplace, 8 neighbours, positive part": lambda I: np.maximum(convolve(I, 9 * np.eye(3) * [0, 1, 0] - SQ, mode="wrap"), 0) / 3,
 "Laplace, 4 neighbours, size": lambda I: ab(convolve(I, 5 * np.eye(3) * [0, 1, 0] - PL, mode="wrap")),
 "Laplace, 8 neighbours, size": lambda I: ab(convolve(I, 9 * np.eye(3) * [0, 1, 0] - SQ, mode="wrap")) / 3,
 "largest minus smallest of 3 x 3": lambda I: maximum_filter(I, 3, mode="wrap") - minimum_filter(I, 3, mode="wrap"),
 "largest minus smallest of the cross": lambda I: maximum_filter(I, footprint=PL, mode="wrap") - minimum_filter(I, footprint=PL, mode="wrap"),
 "middle minus smallest of 3 x 3 (or largest minus middle)": lambda I: I - minimum_filter(I, 3, mode="wrap"),
 "middle minus smallest of the cross": lambda I: I - minimum_filter(I, footprint=PL, mode="wrap"),
}
r, c = np.mgrid[:64, :64]; say("filters on one flat step of 100: levels on neighbouring pixel lines, across a level edge | across an edge at 45 degrees")
def trim(v): v = np.round(v).astype(int); k = np.nonzero(v)[0]; return list(map(int, v[k[0]:k[-1] + 1])) if len(k) else []
for n, h in F.items():
    a = h(100. * (r >= 32))[20:44, 32]; b = h(100. * (r + c >= 64)); say(f"  {n}: {trim(a)} | {trim([b[32 + k // 2 + k % 2, 32 + k // 2] for k in range(-12, 12)])}")
def lines_of(G, thr=30, MIN=12):
    """profiles across every line of at least MIN pixels, on empty ground: for level, upright, rising, falling"""
    N = G.shape[0]; i = np.arange(N); D = {}
    M = {"level": G, "upright": G.T, "rising": np.stack([G[i, (k - i) % N] for k in range(N)]), "falling": np.stack([G[i, (k + i) % N] for k in range(N)])}
    for n, m in M.items():
        l = m > thr; done = np.zeros_like(l); R = []; al = []
        for k in range(N):
            d = np.diff(np.r_[0, l[k].astype(int), 0]); al += [(b - a, k, a) for a, b in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]) if b - a >= MIN]
        for L, k, a in sorted(al, reverse=True):
            if done[k, a:a + L].mean() > .3: continue
            P = m[np.ix_(np.arange(k - 9, k + 10) % N, np.arange(a, a + L))]; p = np.median(P, 1); lo = hi = 9
            while lo > 0 and p[lo - 1] > thr: lo -= 1
            while hi < 18 and p[hi + 1] > thr: hi += 1
            done[np.arange(k - 9 + lo, k - 9 + hi + 1) % N, a:a + L] = 1
            if hi - lo > 6 or lo < 3 or hi > 15 or (P[np.r_[0:max(lo - 1, 0), min(hi + 2, 19):19]] > thr).mean() > .25: continue
            core = P[lo:hi + 1]; R.append((hi - lo + 1, L, core.mean(), (P[lo - 1].mean() + P[hi + 1].mean()) / 2, p[lo:hi + 1], np.median(np.r_[P[lo - 1], P[hi + 1]]), core))
        D[n] = R
    return D
LV = np.array([105, 201, 255])
def rep(name, G):
    D = lines_of(G); say(name)
    for n, R in D.items():
        if not R: say(f"  {n}: no line"); continue
        core = np.concatenate([q[6].ravel() for q in R]); near = (ab(core[:, None] - LV).min(1) <= 8).mean(); side = np.mean([q[5] for q in R]) * 2 / np.mean([q[2] * q[0] + 2 * q[5] for q in R])
        say(f"  {n}: {len(R)} lines, pixel lines side by side {dict(sorted(Counter(q[0] for q in R).items()))}; brightness just beside the core {side:.3f} of all; line pixels within 8 of the three levels {near:.2f}; within one line, lowest over highest pixel line (2 or more) {np.median([q[4].min() / q[4].max() for q in R if q[0] > 1] or [np.nan]):.2f}")
    return D
D = rep("BROTHER, lines of 12 or more on empty ground (exact directions)", g)
# control: bars drawn, outlined, then turned
rng = np.random.default_rng(4); I = np.zeros((760, 760))
for k in range(12, 740, 14):
    for j in range(20, 700, 60): I[j:j + 40, k:k + rng.integers(3, 9)] = 1
Fm = F["middle minus smallest of 3 x 3 (or largest minus middle)"]; o = np.maximum(Fm(I), 0) * 255; q = slice(124, 636)
rep("control: drawn bars, turned by 45 degrees, then outlined (middle minus smallest)", Fm(rotate(I, 45, reshape=False, order=0)[q, q]) * 255)
for n, k in (("nearest", 0), ("bilinear", 1), ("bicubic", 3)): rep(f"control: outlined first, then turned by 45 degrees, {n}", np.clip(rotate(o, 45, reshape=False, order=k), 0, 255)[q, q])
# speckle
d = empty(lit); m = d > .3; z = np.where(m, g, np.nan); v = np.nanmean(z); w = np.where(m, g - v, 0); cor = lambda a, b: (w * shift(w, a, b)).sum() / np.sqrt((w ** 2 * shift(m, a, b)).sum() * (shift(w, a, b) ** 2 * m).sum())
say("speckle (over 30% lit within 8 pixels), likeness to the pixel one beside, one below, one down-right, one down-left, two beside, two below:", " ".join(f"{cor(*k):.3f}" for k in ((0, 1), (1, 0), (1, 1), (1, -1), (0, 2), (2, 0))))
s = rng.random((760, 760)) * (rng.random((760, 760)) < .5); s = Fm(s); ww = lambda X: [round(float(np.corrcoef(X[2:-2, 2:-2].ravel(), np.roll(X, (-a, -b), (0, 1))[2:-2, 2:-2].ravel())[0, 1]), 3) for a, b in ((0, 1), (1, 0), (1, 1), (1, -1), (0, 2), (2, 0))]
say("  the same for drawn speckle outlined last:", ww(s[q, q]), "| outlined, then turned by nearest pixel:", ww(rotate(s, 45, reshape=False, order=0)[q, q]))
say(f"signs: pixels under the ground's level (0 or 1): none can be, the lowest level is {A.min():.0f}; share of pixels at 0 or 1: {(g <= 1).mean():.3f}")
say("levels, pixels of all channels together, peaks with their counts:", [(int(k), int(n)) for k, n in enumerate(np.bincount(A.astype(int).ravel())) if n > 1000 and k > 10])
l = A > 30; say(f"lit pixels {lit.sum()}: all three channels lit {l.all(2)[lit].mean():.3f}, two {(l.sum(2) == 2)[lit].mean():.3f}, one {(l.sum(2) == 1)[lit].mean():.3f}")
