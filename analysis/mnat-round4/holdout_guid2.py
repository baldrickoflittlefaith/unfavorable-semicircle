"""holdout_guid2.py POINTS.tsv PUB.pkl NAMES : as holdout_guid.py, with the measured likeness of neighbouring errors. Marks: CHECKS.txt, step 4b"""
import sys, re, pickle, numpy as np
A = sys.argv[:]; src = open("../holdout-source/entries.py").read().split('if __name__')[0]; sys.argv = [A[0], A[1], "/dev/null"]; exec(src); q = pickle.load(open(A[2], "rb")); X = rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])"
y = P[3452:5336]; path, lo, _ = parse(y); E = []; W = []
raw = y[:2 * (len(y) // 2):2] - 1
for i, w in path:
    if isinstance(w, str) and w: t = KEY[w].astype(float); r = raw[i + 4:i + 4 + len(t)] - t; E.append(r); W.append((i + 4 + 9, t[9:9 + 22]))
L = 8; cv = np.array([np.nanmean(np.concatenate([(e - np.nanmean(np.concatenate(E)))[:len(e) - k] * (e - np.nanmean(np.concatenate(E)))[k:] for e in E])) for k in range(L)]); mu = np.nanmean(np.concatenate(E)); print("known signs %d; mean error %.1f, spread %.1f; likeness to the next signs %s" % (sum(np.isfinite(e).sum() for e in E), mu, np.sqrt(cv[0]), np.round(cv / cv[0], 2)))
def weight(n): K = np.array([[cv[abs(a - b)] * (1 - abs(a - b) / L) if abs(a - b) < L else 0 for a in range(n)] for b in range(n)]) + np.eye(n) * 4; return np.linalg.inv(K)
def score(v, C): d = v - mu - C; f = np.isfinite(v); K = weight(len(v)); K = np.linalg.inv(np.linalg.inv(K)[np.ix_(f, f)]); d = d[:, f]; return -.5 * np.einsum("ij,jk,ik->i", d, K, d)
al = {}
for i, p in enumerate(q):
    for m in re.finditer(X, p[1]): al.setdefault(m.group(), set()).add(i)
N = sorted(al); C = np.array([list(g) for g in N], float); fam = {380, 444, 915, 1364, 1369}; amp = set()
for p in q:
    g = [(m.start(), m.group()) for m in re.finditer(X, p[1])]
    for m in re.finditer(rb"AddMovementInput", p[1]): amp |= set([b for a, b in g if a < m.start()][-1:])
base = (4058 - 3452) // 2 + 21; rng = np.random.default_rng(1)
for nm, off in (("the number of the box", 0), ("start 2 too early", -2), ("start 2 too late", 2)):
    v = raw[base + off:base + off + 32]; s = score(v, C); o = np.argsort(-s); print("%s: first ten:" % nm, ["%s%s %.1f" % ("T" if al[N[k]] & fam else "-", "A" if N[k] in amp else "-", s[k] - s[o[0]]) for k in o[:10]], "| T: template family, A: calls AddMovementInput")
R = np.array([rng.choice(np.frombuffer(b"0123456789ABCDEF", "u1"), 32) for _ in range(60000)], float); v = raw[base:base + 32]; print("60,000 invented numbers: best %.1f against the first public one" % (score(v, R).max() - score(v, C).max()), "; a template box with AddMovementInput against the invented: place", 1 + (score(v, R) > max(score(v, C)[[N.index(a) for a in amp if al[a] & fam]])).sum())
a = [];
for i, t in W:
    v = raw[i:i + 22]
    if np.isfinite(v).sum() > 18: O = np.array([rng.permutation(t) for _ in range(20000)]); a.append(1 + (score(v, O) > score(v, t[None])[0]).sum())
print("CONTROL, 'FindInBlueprintManager' against 20,000 orders of its letters: places", a)
