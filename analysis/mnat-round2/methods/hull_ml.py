"""hull_ml.py BYTES.npy VOCAB.pkl EN.tsv : most probable whole letters of the texts in HULL. Marks: CHECKS.txt, 2e and 2f."""
import sys, pickle, collections, numpy as np
src = open("analysis/mnat-round2/methods/hull_text.py").read(); exec(src[src.index("import sys"):src.index("P = places()")]); P = places()
Q = 6                                                                                      # reach of the likeness
def known(i, L):
    n = L - 5; q = b[i + 4:i + 4 + n]; c = [w for w in KNOWN if len(w) == n and np.sqrt(((q - list(w.encode())) ** 2).mean()) < 2.1]; return c[0] if c else None
K = [(i, L, known(i, L)) for i, L in P]; K = [k for k in K if k[2]]
def cov(leave=None):
    s = np.zeros(Q); c = np.zeros(Q); mu = []
    for i, L, w in K:
        if w == leave: continue
        d = b[i + 4:i + 4 + len(w)] - list(w.encode()); mu += list(d)
    m = np.mean(mu)
    for i, L, w in K:
        if w == leave: continue
        d = b[i + 4:i + 4 + len(w)] - list(w.encode()) - m
        for q in range(min(Q, len(d))): s[q] += (d[q:] * d[:len(d) - q]).sum(); c[q] += len(d) - q
    r = s / c * (1 - np.arange(Q) / Q) ** .5; return m, r
def matrix(r, n): d = abs(np.subtract.outer(range(n), range(n))); M = np.where(d < Q, r[np.minimum(d, Q - 1)], 0); e, V = np.linalg.eigh(M); return (V * np.maximum(e, .06 * r[0])) @ V.T
def decode(q, m, r, chars=None, B=4000):
    n = len(q); y = q - m; Ri = np.linalg.inv(matrix(r, n)); U = np.linalg.cholesky(Ri[::-1, ::-1]).T[::-1, ::-1]     # lower: row i uses letters 0..i
    beam = [(0., ())]
    for i in range(n):
        c0 = [v for v in range(int(y[i]) - 3, int(y[i]) + 5) if chars is None or chr(v) in chars]; nw = []
        for s, t in beam:
            a = sum(U[i, j] * (y[j] - t[j]) for j in range(i))
            for v in c0: nw.append((s - .5 * (a + U[i, i] * (y[i] - v)) ** 2, t + (v,)))
        beam = sorted(nw, key=lambda t: -t[0])[:B]
    if not beam: return None
    l = np.array([s for s, _ in beam]); p = np.exp(l - np.logaddexp.reduce(l)); t = np.array([t for _, t in beam]); best = t[0]; return "".join(map(chr, best)), [float(p[t[:, i] == best[i]].sum()) for i in range(n)], [("".join(map(chr, t[j])), round(float(p[j]), 2)) for j in range(min(6, len(p)))]
print("error: mean %.2f, strength %.2f, likeness from byte to byte" % (cov()[0], cov()[1][0] ** .5), np.round(cov()[1] / cov()[1][0], 2))
pr, ok, whole = [], [], []
for i, L, w in K:
    m, r = cov(w); t, p, _ = decode(b[i + 4:i + 4 + len(w)], m, r); pr += p; ok += [x == y for x, y in zip(t, w)]; whole.append(t == w)
pr, ok = np.array(pr), np.array(ok); print("known texts: letters exact %.1f%% of %d, whole texts %d of %d" % (100 * ok.mean(), len(ok), sum(whole), len(whole)))
for lo, hi in ((0, .5), (.5, .7), (.7, .9), (.9, 1.01)): g = (pr >= lo) & (pr < hi); print("  probability %.1f to %.1f: %d letters, right %.0f%%" % (lo, hi, g.sum(), 100 * ok[g].mean() if g.any() else 0))
m, r = cov()
# several hearings of one word added
print("\nwords heard several times, averaged:"); 
for w in KNOWN:
    I = [i for i, L, x in K if x == w]
    if len(I) > 1: a = np.mean([b[i + 4:i + 4 + len(w)] for i in I], 0); print("  %-12s %2d places  %r  largest error %.2f" % (w, len(I), "".join(chr(int(round(x - m))) for x in a), abs(a - m - list(w.encode())).max()))
print("\nnumbers and single letters:")
for i, L in P:
    if known(i, L): continue
    q = b[i + 4:i + L - 1]; T = 5480.85 / 44100 + i / 1829.7245
    if len(q) == 1: print("  %6d %6.2f s  %.1f" % (i, T, q[0] - m))
    elif q.max() < 60: 
        x = decode(q, m, r, "0123456789.-"); 
        if x: print("  %6d %6.2f s  %-8s %s  %s" % (i, T, x[0], np.round(x[1], 2), x[2] if len(q) > 3 else ""))
words = collections.defaultdict(set)
for l in open(sys.argv[3]): w = l.split("\t")[0]; words[len(w)].add(w.capitalize())
for x in pickle.load(open(sys.argv[2], "rb"))[1]:
    if x.isalpha() and x.isascii(): words[len(x)].add(x)
words[6].add("Paddle"); q = b[4034:4047] - m; Ri = np.linalg.inv(matrix(r, 13))
def e(t): y = q - list(t.encode()); return float(y @ Ri @ y / 13)
print("\nbyte 4030, length byte %.1f:" % b[4030], decode(b[4034:4047], m, r)[2])
for pre, n, post, true in (("L", 6, " Speed", "Paddle"), ("LPaddle ", 5, "", "Speed")):
    z = sorted((e(pre + w + post), w) for w in words[n]); print("place of", true, 1 + [w for _, w in z].index(true), "of", len(z), [(w, round(x, 2)) for x, w in z[:6]])
print("first letter", sorted((round(e(chr(c) + "Paddle Speed"), 2), chr(c)) for c in range(32, 127))[:5], "; known texts have", round(float(np.mean([(lambda d: d @ np.linalg.inv(matrix(r, len(d))) @ d / len(d))(b[i + 4:i + 4 + len(w)] - m - list(w.encode())) for i, L, w in K])), 2), "on average")
