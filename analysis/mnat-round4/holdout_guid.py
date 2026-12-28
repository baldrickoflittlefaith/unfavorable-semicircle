"""holdout_guid.py POINTS.tsv PUB.pkl : the number of the box that calls AddMovementInput in HOLDOUT against all public numbers. Marks: CHECKS.txt, step 4"""
import sys, re, pickle, numpy as np
P = np.array([float(l.split("\t")[1]) for l in open(sys.argv[1]) if l[0].isdigit()]); q = pickle.load(open(sys.argv[2], "rb")); X = rb"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])"
al = {}
for i, p in enumerate(q):
    for m in re.finditer(X, p[1]): al.setdefault(m.group(), set()).add(i)
N = sorted(al); C = np.array([list(g) for g in N], float); fam = {380, 444, 915, 1364, 1369}; y = P[3452:5336]; lo = y[::2] - 1; base = (4058 - 3452) // 2; print("numbers", len(N))
amp = set()
for p in q:
    g = [(m.start(), m.group()) for m in re.finditer(X, p[1])]
    for m in re.finditer(rb"AddMovementInput", p[1]):
        h = [b for a, b in g if a < m.start()]; amp |= set(h[-1:])
print("numbers directly before AddMovementInput", len(amp))
for off in range(19, 24):
    v = lo[base + off:base + off + 32]; f = np.isfinite(v); s = -.5 * np.minimum(((v[f] - C[:, f]) / 9.5) ** 2, 16).sum(1); o = np.argsort(-s); r = {N[k]: j for j, k in enumerate(o)}; t = [(r[g] + 1, bool(al[g] & fam)) for g in amp]; print("start %d, heard signs %d: best - second %.1f; misfit of the best %.1f units; best: %s calls AddMovementInput, template family %s | best place of a template box %d, of a box before AddMovementInput %d (template %s)" % (off, f.sum(), s[o[0]] - s[o[1]], np.sqrt(np.mean((v[f] - C[o[0]][f]) ** 2)), N[o[0]] in amp, bool(al[N[o[0]]] & fam), 1 + min(j for j, k in enumerate(o) if al[N[k]] & fam), min(t)[0], min(t)[1]))
