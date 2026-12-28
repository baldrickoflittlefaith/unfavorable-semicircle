"""Box-free test for points sorted by repeated splitting. Take a stretch of the video, find the moment and the single flat cut (across red,
green or blue) that best parts 'before' from 'after', note the share of colours on the wrong side, then do the same to both parts, 5 deep
(31 stretches). Sorted points part cleanly every time. Decided before looking: ROOT passes only if its average is below all 100 drifting
series made as in root_control.py. DUAL is the known case."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
G = np.linspace(.15, .85, 29)
def split(x):
    """Best (share wrong, moment). Balanced: the two sides count equally."""
    z = x[np.linspace(0, len(x) - 1, min(len(x), 1500)).astype(int)]; n = len(z); best = (1, 0)
    for c in range(3):
        o = np.argsort(z[:, c] + 1e-4 * np.arange(n) % 1e-3, kind="stable")          # o: moments, from low to high value
        for g in G:
            t = int(g * n); early = np.cumsum(o < t) / t; late = np.cumsum(o >= t) / (n - t); w = (1 - np.abs(early - late).max()) / 2
            if w < best[0]: best = (w, g)
    return best
def score(p, depth=5):
    parts, out = [p], []
    for d in range(depth):
        new, e = [], []
        for x in parts: w, g = split(x); e.append(w); k = int(g * len(x)); new += [x[:k], x[k:]]
        out.append(np.mean(e)); parts = new
    return np.array(out)
def to709(a): y = a @ np.array([.299, .587, .114]); u, v = (a[:, 2] - y) / 1.772, (a[:, 0] - y) / 1.402; r, b = y + 1.5748 * v, y + 1.8556 * u; return np.stack([r, (y - .2126 * r - .0722 * b) / .7152, b], 1)
med = lambda x: np.median(x[:len(x) // 12 * 12].reshape(-1, 12, 3), 1)
f = lambda s: " ".join("%.3f" % v for v in s) + " | average %.3f" % s.mean()
a = to709(raw601(ARCH + "♐ROOT.webm", "root")); p = med(a[a.max(1) >= 14]); S = P + "/viewer/composites/series/"; print("share on the wrong side at depth 1 to 5 (.5 would be no parting at all)"); R = score(p); print("ROOT  ", f(R))
D = med(np.concatenate([np.fromfile(f"{S}dual-{i}.rgb", np.uint8).reshape(-1, 3) for i in range(10)]).astype(np.float32)); print("DUAL  ", f(score(D[np.abs(D).max(1) > 3])))
r = np.random.default_rng(2); F = np.fft.rfft(p - p.mean(0), axis=0); C = np.array([score(np.fft.irfft(F * np.exp(2j * np.pi * r.random(len(F)))[:, None], len(p), axis=0)) for _ in range(100)])
print("100 drifting series, middle", f(np.median(C, 0))); print("100 drifting series, lowest", f(C.min(0)), "| lowest average %.3f, below ROOT: %d of 100" % (C.mean(1).min(), (C.mean(1) <= R.mean()).sum()))
