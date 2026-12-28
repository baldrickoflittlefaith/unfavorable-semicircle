"""Could any slow drift look like tree order? 40 series with ROOT's own drift but no order: each channel's changes over time keep their
strengths at every speed, with random timing (one timing shift shared by all three channels, so their links stay). Best of 48 orders each. Also
DUAL and LOCUS for scale, and ROOT's own clearest sign: at each halving of the box, how cleanly the video finishes one half first."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
import itertools
s = open(P + "/analysis/ramps/treeorder.py").read(); ns = {"np": np}; exec(s[s.index("def key("):s.index("def score(")], ns); key = ns["key"]
r = np.random.default_rng(1); I = np.sort(r.random((2, 100000)), 0)
def rel(k): i, j = (I * len(k)).astype(int); m = k[i] != k[j]; return float((k[i][m] > k[j][m]).mean())
def best(p):
    lo, hi = np.percentile(p, .1, 0), np.percentile(p, 99.9, 0); R = []
    for fl in itertools.product((1, -1), repeat=3):
        f = np.array(fl)
        for q in itertools.permutations(range(3)): R.append((rel(key(p * f, np.minimum(lo * f, hi * f), hi - lo, q, 4)), "".join("+-"[fl[x] < 0] + "RGB"[x] for x in q)))
    return min(R)
def to709(a):
    """raw601's colours, read again by the BT.709 rule that ROOT's label asks for: in it blue moves between clean levels."""
    y = a @ np.array([.299, .587, .114]); u, v = (a[:, 2] - y) / 1.772, (a[:, 0] - y) / 1.402; r, b = y + 1.5748 * v, y + 1.8556 * u; return np.stack([r, (y - .2126 * r - .0722 * b) / .7152, b], 1)
a = to709(raw601(ARCH + "♐ROOT.webm", "root")) if "601" not in sys.argv else raw601(ARCH + "♐ROOT.webm", "root"); print("axes: red, green, blue by the", "BT.601" if "601" in sys.argv else "BT.709", "rule"); c = a[a.max(1) >= 14]; p = np.median(c[:len(c) // 12 * 12].reshape(-1, 12, 3), 1); print("ROOT", best(p))
S = P + "/viewer/composites/series/"; L = lambda n, k: np.concatenate([np.fromfile(f"{S}{n}-{i}.rgb", np.uint8).reshape(-1, 3) for i in k]).astype(np.float32)
for n, x in (("DUAL", L("dual", range(10))), ("LOCUS 0-7", L("locus", range(8)))): x = x[:len(x) // 12 * 12].reshape(-1, 12, 3); print(n, best(np.median(x, 1)))
F = np.fft.rfft(p - p.mean(0), axis=0); B = []
for i in range(40):
    ph = np.exp(2j * np.pi * r.random(len(F)))[:, None]; q = np.fft.irfft(F * ph, len(p), axis=0) + p.mean(0); B.append(best(q)[0])
print("40 drifting series without order, best of 48 each: lowest %.3f, middle %.3f, highest %.3f" % (min(B), np.median(B), max(B)))
# The same, with the box tuned (1,500 tries) for ROOT and for 20 of the drifting series, so that both have the same freedom.
def tuned(p, nm, n=1500, seed=0):
    r2 = np.random.default_rng(seed); f = np.array([1 if nm[nm.index(c) - 1] == "+" else -1 for c in "RGB"]); q = tuple("RGB".index(c) for c in nm if c in "RGB"); Q = p * f; lo, hi = np.percentile(Q, .1, 0), np.percentile(Q, 99.9, 0); l, s = lo, hi - lo; b = rel(key(Q, l, s, q, 4))
    for i in range(n):
        w = (10 * .992 ** i + .1) * (hi - lo) / 100; l2, s2 = l + r2.normal(0, 1, 3) * w * (r2.random(3) < .5), s + r2.normal(0, 1, 3) * w * (r2.random(3) < .5)
        if (s2 > .5 * (hi - lo)).all() and (v := rel(key(Q, l2, s2, q, 4))) < b: b, l, s = v, l2, s2
    k = key(Q, l, s, q, 2); runs = (np.diff(k) != 0).sum() + 1; return b, runs / len(np.unique(k)), l * f, s
b, v, l, s = tuned(p, best(p)[1]); print("tuned: ROOT %.3f, each of the 64 cells entered %.1f times on average" % (b, v), "| box corner", l.round(1), "size", s.round(1)); T = []
for i in range(20):
    ph = np.exp(2j * np.pi * r.random(len(F)))[:, None]; q = np.fft.irfft(F * ph, len(p), axis=0) + p.mean(0); T.append(tuned(q, best(q)[1])[:2])
for d in (1, 2, 3, 4, 5): k = key(p * np.array([1 if best(p)[1][best(p)[1].index(c_) - 1] == "+" else -1 for c_ in "RGB"]), np.minimum(l * 1, l * 1) * np.array([1 if best(p)[1][best(p)[1].index(c_) - 1] == "+" else -1 for c_ in "RGB"]), s, tuple("RGB".index(c_) for c_ in best(p)[1] if c_ in "RGB"), d); print("   split %d deep: %.3f of random pairs in the wrong order" % (d, rel(k)))
T = np.array(T); print("tuned: 20 drifting series: lowest %.3f, middle %.3f; cells entered at least %.1f times, middle %.1f" % (T[:, 0].min(), np.median(T[:, 0]), T[:, 1].min(), np.median(T[:, 1])))
# Pictures: the cloud from three sides, brightness = how near, colour = the colour itself
u, n = np.unique(np.rint(c).astype(int).clip(0, 255), axis=0, return_counts=True); u = u[n >= 2]; print("different colours seen at least twice:", len(u)); V = []
for x, y, z in ((0, 1, 2), (0, 2, 1), (2, 1, 0)):
    im = np.zeros((560, 560, 3)); o = np.argsort(u[:, z]); w = u[o]; X, Y = (w[:, x] - w[:, x].min()) * 4, 556 - (w[:, y] - w[:, y].min()) * 4
    for dx in range(4):
        for dy in range(4): ok = (X + dx < 560) & (Y + dy >= 0); im[(Y + dy)[ok], (X + dx)[ok]] = w[ok]
    V.append(im)
Image.fromarray(np.hstack(V).clip(0, 255).astype(np.uint8)).save(HERE + "/pictures/root-three-sides.png") if "601" not in sys.argv else None
