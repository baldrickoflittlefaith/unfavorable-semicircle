"""SUPERSEDED on 24 December 2026 by one_cut.py: ph below takes "- of" where "+ of" is right, so the nine displacements it prints do not exist. Kept as run.
order4.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz : the test of analysis/holdout-file/order.py again, on a circle twice as large.
order.py compares places modulo two points (17.64 samples). A record is four points (35.28). In 20 characters one of its two halves is quiet (its two points always agree) and the other loud, so the place of the QUIET half can be followed modulo a whole record.
WRITTEN BEFORE RUNNING. If neighbours of the alphabet were cut one after another from one stream of records, every join that order.py found between two such characters (d-e, e-f, f-g, g-h, h-i, m-n, n-o, o-p) must also fit modulo 35.28, within 0.5 sample. If the halves have nothing to do with each other, each fits with chance 1/2: all 8 by luck 1 in 256."""
import sys, re, numpy as np
d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); lab = np.load(sys.argv[3])["lab"]; place = np.load(sys.argv[4])["place"]
G = sorted(key); n = len(G); I = {key[g]: g for g in G}; P = 35.28
quiet = {}
for m in re.finditer(r"^'(.)'\s+\[([^\]]+)\]", open("analysis/holdout-file/numbers_test.txt").read(), re.M):
    a = np.array([float(v) for v in m[2].split()]); s = np.flatnonzero(a > .985)
    if len(s) == 1: quiet[m[1]] = int(s[0])
D = np.diff(d["pos"]); ok = np.isfinite(D); a, c, D = lab[:-1][ok], lab[1:][ok], D[ok]
X = np.zeros((len(D) + 1, 2 * n)); r = np.arange(len(D)); X[r, a] = 1; X[r, n + c] += 1; X[r, n + a] -= 1; X[-1, n:] = 1
s = np.linalg.lstsq(X, np.r_[D, 0], rcond=None)[0]; L, of = s[:n], s[n:]; wrap = lambda x: (x + P / 2) % P - P / 2
ph = {k: place[I[k]] * 8.82 / 24 + q * 8.82 - of[I[k]] for k, q in quiet.items()}
print("characters with one quiet half:", " ".join(sorted(quiet)))
for x, y in ("de", "ef", "fg", "gh", "hi", "mn", "no", "op"): print("%s%s  miss %+.2f of 35.28" % (x, y, wrap(ph[y] - ph[x] + L[I[x]])))
run = 0; out = []
for k in "abcdefghijklmnopqrstuvwxyz":
    if k in ph: out.append("%s %+.2f" % (k, wrap(ph[k] + run)))
    run += round(L[I[k]]) if k in I else 44106
base = float(out[[o[0] for o in out].index("d")].split()[1]); print("place against one unbroken cut (d = 0), modulo 35.28:", "  ".join("%s %+.2f" % (o[0], wrap(float(o.split()[1]) - base)) for o in out))
