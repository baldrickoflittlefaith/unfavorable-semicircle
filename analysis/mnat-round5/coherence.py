"""coherence.py LETTERS.tsv : do our readings of the poem's letters sit on whole bytes? After mnat's integer coherence. Marks: CHECKS.txt, step 10b"""
import sys, csv, numpy as np
R = [r for r in csv.DictReader((l for l in open(sys.argv[1], encoding="utf-8")), delimiter="\t")]; g = np.random.default_rng(1)
def col(c): return np.array([float(r[c]) for r in R if r[c] and r[c] != "nan" and "," not in r[c] and " " not in r[c].strip() and len(r["read"]) == 1 and r["read"].isalpha() and r["read"].isascii()])
S = np.linspace(.98, 1.02, 161); D = np.linspace(-.5, .5, 41)
def best(v):
    m = np.median(v); z = np.exp(2j * np.pi * (m + (v - m) * S[:, None])).mean(1); C = np.real(z[:, None] * np.exp(2j * np.pi * D)); i, j = np.unravel_index(C.argmax(), C.shape); return C[i, j], S[i], D[j]
for c in ("fend12", "fond_right", "max_tend", "combined"):
    v = col(c); b = best(v); r = np.sort([best(np.floor(v) + g.random(len(v)))[0] for _ in range(100)]); print("%-10s %d letters: coherence as read %.3f, best %.3f at scale %.4f shift %+.3f | random fractions, 99th of 100: %.3f" % (c, len(v), np.cos(2 * np.pi * v).mean(), *b, r[98]))
