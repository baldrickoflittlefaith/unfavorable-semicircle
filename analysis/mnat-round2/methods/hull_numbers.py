"""hull_numbers.py BYTES.npy VOCAB.pkl EN.tsv : the numbers typed into HULL's Blueprint and the field round "LPaddle Speed". Marks: CHECKS.txt, test 3."""
import sys, itertools, numpy as np
s = open("analysis/mnat-round2/methods/hull_ml.py").read(); exec(s[s.index("import sys"):s.index('print("error')])
m, r = cov(); np.set_printoptions(linewidth=170, precision=1, suppress=True)
print("bytes 4008 to 4056:", b[4008:4056] - 0.); print("known label: bytes round the first 'Target' at 5766:", b[5746:5782])
C = np.array([list(("".join(t)).encode()) for t in itertools.product("0123456789.", repeat=4) if t.count(".") <= 1 and t[0] not in "0."], float); names = ["".join(map(chr, map(int, c))) for c in C]
R5 = np.linalg.inv(matrix(r, 5)); R4 = np.linalg.inv(matrix(r, 4))
def l5(q): D = q - m - np.c_[np.full(len(C), 45.), C]; return -.5 * np.einsum("ij,jk,ik->i", D, R5, D)
def l4(q): D = q - m - C; return -.5 * np.einsum("ij,jk,ik->i", D, R4, D)
lse = np.logaddexp.reduce
def stat(a, c): x, y = l5(a), l4(c); return lse(x + y) - lse(x) - lse(y) + np.log(len(C))      # evidence for one common number against two free ones
errs = {n: [b[i + 4:i + 4 + n] - m - np.array(list(w[:n].encode())) + m for i, L, w in K if len(w) >= n] for n in (4, 5)}
rng = np.random.default_rng(3)
def made(same, first):
    i = rng.integers(len(C)); j = i
    if not same:
        o = np.flatnonzero((C[:, 0] == C[i, 0]) & (np.arange(len(C)) != i)) if first else np.arange(len(C)); j = o[rng.integers(len(o))]
    return stat(np.r_[45., C[i]] + errs[5][rng.integers(len(errs[5]))], C[j] + errs[4][rng.integers(len(errs[4]))])
S = np.array([made(1, 0) for _ in range(1000)]); Dn = np.array([made(0, 1) for _ in range(1000)])
for nm, a, c in (("4.31 and 10.48 s", 7653, 18947), ("7.76 and 7.13 s", 13975, 12816), ("crossed: 4.31 and 7.13 s", 7653, 12816), ("crossed: 7.76 and 10.48 s", 13975, 18947)):
    qa, qc = b[a + 4:a + 9], b[c + 4:c + 8]; v = stat(qa, qc); l = l5(qa) + l4(qc); p = np.exp(l - lse(l)); o = np.argsort(-p)[:14]
    print("%s: evidence for one number e^%.1f; better than %.1f%% of different pairs with the same first digit; better than %.0f%% of equal pairs" % (nm, v, 100 * (Dn < v).mean(), 100 * (S < v).mean())); print("    if one:", [(names[i], round(float(p[i]), 2)) for i in o]); print("    place of the first sign, each digit:", [{chr(int(x)): round(float(p[C[:, k] == x].sum()), 2) for x in np.unique(C[:, k]) if p[C[:, k] == x].sum() > .03} for k in range(4)])
for a in (7653, 12816, 13975, 18947): print(a, "bytes round it", b[a - 14:a + 34])
