"""Question 2, is it a 24-bit picture: shifts of the low place inside ##. groups, and row lengths.   PY -B rows.py WORK FILES.tsv > rows.txt"""
from common import *
from stats import rows3, cut, stat
def shifts(b):
    n = len(b); k = 12; c = np.r_[0, np.cumsum(b[3:] == b[:-3])]; h = np.r_[0, np.cumsum(b)]; i = np.arange(n - k); ok = (c[i + k - 3] - c[i] == k - 3) & (h[i + k] - h[i] == 8); d = np.flatnonzero(np.diff(np.r_[0, ok, 0])); S = [(a, z - 1 + k, (a + int(np.flatnonzero(~b[a:a + 3])[0])) % 3) for a, z in zip(d[::2], d[1::2])]; c = [0, 0, 0]
    for (a, z, p), (a2, z2, p2) in zip(S, S[1:]):
        if a2 - z < 40: c[(p2 - p) % 3] += 1
    return len(S), c
def phi(x, F=None):
    n = len(x); m = 1 << 19; f = np.fft.rfft(x, m); a = np.fft.irfft(f * f.conj(), m)[:40001]; return a / (n - np.arange(40001)) / x.var()
def rowtest(b):
    x = b.astype("f8"); keep = ~rows3(b); x[~keep] = b[keep].mean(); x -= x.mean(); g = np.random.default_rng(1); q = phi(x); k = len(x) // 1000; y = x[:k * 1000].reshape(-1, 1000); c = []
    for _ in range(200): c.append(phi(y[g.permutation(k)].ravel())[1000:].max())
    lim = max(c); w = np.arange(1000, 20001); good = w[(q[w] > lim) & (q[2 * w] > lim)]; o = np.argsort(-q[1000:])[:5] + 1000; w0 = np.arange(60, 1000); loc = np.array([q[a] - np.median(q[max(60, a - 30):a + 31]) for a in w0]); return lim, good, [(int(a), round(float(q[a]), 3)) for a in o], (int(w0[loc.argmax()]), round(float(loc.max()), 3)), q
def line(n, b):
    s, c = shifts(b); lim, good, o, loc, q = rowtest(b); t = "row length %d (%d lengths pass)" % (good[np.argmax(q[good])], len(good)) if len(good) else "no row length of 1,000 to 20,000"; print("%-32s strict ##. pieces %4d; low place stays %3d, moves by 1 %3d, by 2 %3d | highest of 200 mixed lists %.3f; best %s -> %s | under 1,000: %s" % (n, s, *c, lim, o, t, loc), flush=True)
if __name__ == "__main__":
    line("DIAGONAL", diagonal()); L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; g = np.random.default_rng(3); n = {"picture": 0, "program": 0}
    for num in g.permutation(len(L)):
        kind, tag, size, path = L[num]; size = int(size)
        if kind not in n or n[kind] >= 12 or size < N + 100: continue
        a = int(g.integers(0, size - N)); v = np.asarray(np.memmap(path, "u1", "r")[a:a + N]); b = cut(v)
        if abs(b.mean() - HIGH) > .05 or not .03 < (b[1:] != b[:-1]).mean() < .3: continue
        n[kind] += 1; h = bytes(np.asarray(np.memmap(path, "u1", "r")[:18])); w = (h[12] + 256 * h[13]) * h[16] // 8 if path.endswith(".tga") else 0; line("%s %d%s" % (kind, num, ", row %d" % w if w else ""), b)
