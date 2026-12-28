"""hull_text.py BYTES.npy VOCAB.pkl EN.tsv : texts of the Blueprint in HULL in whole letters. Marks: CHECKS.txt, 2d and 2e. BYTES.npy from hull_read.py (copy 0)."""
import sys, pickle, collections, numpy as np
b = np.load(sys.argv[1]); KNOWN = "Target K2Node struct object float exec bool false ReturnValue execute NewLocation bSweep InVec self then".split() + ["0, 0, 0"]
def snap(i, L, period=2):
    """bytes i..i+L-1 as whole numbers after removing an alternating part"""
    q = b[i:i + L]; k = np.arange(L); s = np.where(k % 2, -1., 1.) if period == 2 else np.cos(2 * np.pi * k / 3); u = np.linspace(-1, 1, L); w = np.ones(L); best = (9e9,)
    fixed = np.r_[1:4, L - 1]
    for a in np.arange(-2.5, 2.51, .1):
        for c in np.arange(-1, 1.01, .2):
            y = q - (a + c * u) * s; d = y - np.round(y); d[fixed] = np.clip(y[fixed], 0, None) * .7 + np.clip(-y[fixed], 0, None); d[0] = y[0] - (L - 4); e = (d ** 2).sum() + .02 * a * a + .05 * c * c
            if e < best[0]: best = (e, np.round(y).astype(int), a, c)
    return best
def places(tol=3.5):
    o = []; i = 0
    while i < len(b) - 8:
        hit = None
        if 1.5 <= b[i] <= 120 and (b[i + 1:i + 4] <= tol).all():
            for n in sorted({int(round(b[i])) + d for d in (-2, -1, 0, 1, 2)}, key=lambda n: abs(n - b[i])):
                if n < 2 or i + 4 + n > len(b): continue
                q = b[i + 4:i + 3 + n]
                if b[i + 3 + n] <= tol and (q > 29).all() and (q < 128).all(): hit = n; break
        if hit: o.append((i, hit + 4)); i += hit + 4
        else: i += 1
    return o
P = places(); 
for per in (2, 3):
    ex = near = tot = raw = 0; by = collections.defaultdict(list)
    for i, L in P:
        n = L - 5; q = b[i + 4:i + 4 + n]
        for w in KNOWN:
            if len(w) == n and np.sqrt(((q - list(w.encode())) ** 2).mean()) < 2.1:
                r = snap(i, L, per)[1][4:4 + n]; d = abs(r - list(w.encode())); ex += (d == 0).sum(); near += (d <= 1).sum(); tot += n; raw += (abs(np.round(q) - list(w.encode())) == 0).sum(); by[w].append(int((d == 0).all()))
    print("period %d: exact before %.1f%%, after %.1f%%, within 1 %.1f%% of %d letters; whole texts right:" % (per, 100 * raw / tot, 100 * ex / tot, 100 * near / tot, tot), {w: "%d/%d" % (sum(v), len(v)) for w, v in by.items()})
print()
for i, L in P:
    n = L - 5; r = snap(i, L); t = "".join(chr(x) for x in r[1][4:4 + n])
    if t not in KNOWN and not any(len(w) == n and np.sqrt(((b[i + 4:i + 4 + n] - list(w.encode())) ** 2).mean()) < 2.1 for w in KNOWN): print("%6d %6.2f s  %-40r misfit %.2f  plain %s" % (i, 5480.85 / 44100 + i / 1829.7245, t, r[0], np.round(b[i + 4:i + 4 + n], 1)))
words = collections.defaultdict(set)
for l in open(sys.argv[3]): w = l.split("\t")[0]; words[len(w)].add(w.capitalize())
for x in pickle.load(open(sys.argv[2], "rb"))[1]:
    if x.isalpha() and x.isascii(): words[len(x)].add(x)
words[6].add("Paddle"); i = 4030; k = np.arange(18); s = np.where(k % 2, -1., 1.); u = np.linspace(-1, 1, 18); B = np.c_[s, s * u]
def e(t): y = b[i:i + 18] - np.r_[14, 0, 0, 0, list(t.encode()), 0]; g = np.linalg.solve(B.T @ B + np.eye(2) * .1, B.T @ y); return np.sqrt((((y - B @ g))[4:17] ** 2).mean())
for pre, n, post, true in (("L", 6, " Speed", "Paddle"), ("LPaddle ", 5, "", "Speed")):
    r = sorted((e(pre + w + post), w) for w in words[n]); print("place of", true, 1 + [w for _, w in r].index(true), "of", len(r), [(w, round(float(x), 2)) for x, w in r[:6]])
r = sorted((e(chr(c) + "Paddle Speed"), chr(c)) for c in range(32, 127)); print("first letter", [(w, round(float(x), 2)) for x, w in r[:5]])
