"""Question 2: statistics of the sides, for DIAGONAL and for files read in nine ways.   PY -B stats.py WORK FILES.tsv OUT.tsv PART OF   (FILES: kind, set, size, path; OUT has no path, only kind, set and a number)"""
from common import *
READ = {"byte": ("u1", 1), "signed byte": ("i1", 1), "16 bits low first": ("<i2", 2), "16 bits low first, odd": ("<i2", 2), "16 bits high first": (">i2", 2), "32 bits": ("<i4", 4), "fraction": ("<f4", 4), "24 bits": ("i3", 3)}
def values(raw, r):
    t, w = READ[r]
    if "odd" in r: raw = raw[1:]
    if t == "i3": a = raw[:len(raw) // 3 * 3].reshape(-1, 3); return a[:, 0].astype("i4") + 256 * a[:, 1].astype("i4") + 65536 * a[:, 2].view("i1").astype("i4")
    v = np.frombuffer(raw[:len(raw) // w * w].tobytes(), t)
    return np.clip(np.nan_to_num(v.astype("f4"), nan=0, posinf=1, neginf=-1), -1e6, 1e6) if t == "<f4" else v
def cut(v):                                   # threshold nearest to 13.5% high
    k = int(len(v) * (1 - HIGH)); q = np.partition(v, k)[k]; a = v >= q; b = v > q; return a if abs(a.mean() - HIGH) < abs(b.mean() - HIGH) else b
def runs(b): d = np.flatnonzero(b[1:] != b[:-1]) + 1; e = np.r_[0, d, len(b)]; return e[:-1], np.diff(e), b[e[:-1]]
def rows3(b, k=24):
    n = len(b); c = np.r_[0, np.cumsum(b[3:] == b[:-3])]; h = np.r_[0, np.cumsum(b)]; i = np.arange(n - k + 1); ok = (c[i + k - 3] - c[i] == k - 3) & (h[i + k] - h[i] == 2 * k // 3); return np.convolve(ok, np.ones(k, int))[:n] > 0
def stat(b, full=False):
    n = len(b); m = rows3(b); a, l, u = runs(b); A = m.mean(); B = (len(a) - 1) / n; C = l[~u & (l >= 150)].sum() / n; D = int(l[u].max()) if u.any() else 0; E = F = 0; G = 9.
    if full or (A > .02 and .03 < B < .3):
        w = np.zeros(n - 47, "u8")
        for k in range(48): w = w * np.uint64(2) + b[k:n - 47 + k]
        ch = np.r_[0, np.cumsum(b[1:] != b[:-1])]; i = np.arange(n - 48); ok = ch[i + 47] - ch[i] >= 6
        for k in range(1, 13): e = np.r_[0, np.cumsum(b[k:] != b[:-k])]; ok &= e[i + 48 - k] - e[i] > 3
        z = w[:-1][ok]; E = int(len(z) - len(np.unique(z))); s = np.flatnonzero(m)
        if len(s): st = s[np.r_[True, np.diff(s) > 400]]; F = len(st); d = np.diff(st); G = float(d.std() / d.mean()) if len(d) > 2 else 9.
    return A, B, C, D, E, F, G
def like(s, t):
    f = lambda x, y, k: y / k <= x <= y * k
    return f(s[0], t[0], 2) and f(s[1], t[1], 2) and f(s[2], t[2], 2) and f(s[3], t[3], 2) and f(s[4], t[4], 3) and f(s[5], t[5], 3) and s[6] < .6
def far(s, t): return float(np.sqrt(np.mean([np.log(max(x, 1e-4) / y) ** 2 for x, y in zip(s[:4], t[:4])])))
if __name__ == "__main__":
    dia = stat(diagonal(), True)
    if sys.argv[2] == "show":
        p = lambda n, s: print("%-40s A %.3f  B %.4f  C %.3f  D %6d  E %5d  F %3d  G %.2f   like: %s  distance %.2f" % (n, *s, like(s, dia), far(s, dia)))
        p("DIAGONAL", dia); g = np.random.default_rng(1); d = diagonal(); p("in random order", stat(g.permutation(d), True)); k = len(d) // 200; p("blocks of 200 mixed", stat(d[:k * 200].reshape(-1, 200)[g.permutation(k)].ravel(), True))
        for n, f, s in (("SQEN", "SQEN.mp4", 5), ("WINGSET", "WINGSET-AFsdkATR-Jk.webm", 20), ("LANYARD", "♐LANYARD-s-H9-8YWU9c.mp4", 10), ("LOVE", "LOVE-y7FTAXLzWzg.webm", 40)): p(n, stat(cut(dec(P / "one-offs/second-channel" / f, 44100, 1, "-ss", str(s), "-t", "3.82")[0]), True))
        sys.exit()
    part, of = map(int, sys.argv[4:6]); L = [l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; o = open(sys.argv[3], "w")
    for num, (kind, tag, size, path) in enumerate(L):
        if num % of != part: continue
        size = int(size); M = np.memmap(path, "u1", "r")
        for r, (t, w) in READ.items():
            need = min(N * w + 1, size)
            if need < 40000 * w: continue
            for a in np.unique(np.linspace(0, size - need, min(5, max(1, size // need)) if w == 1 else min(3, max(1, size // need))).astype(int) // 4 * 4):
                b = cut(values(np.asarray(M[a:a + need]), r)); 
                if abs(b.mean() - HIGH) > .07: continue
                s = stat(b); o.write("%s\t%s\t%d\t%s\t%d\t%d\t%.3f\t%s\t%.3f\t%d\n" % (kind, tag, num, r, a, len(b), b.mean(), "\t".join("%.4g" % x for x in s), far(s, dia), like(s, dia)))
