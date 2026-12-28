# A sign is wrong in order.py: a noise's offset must be added, not subtracted. The displacements it gives for some letters do not exist. analysis/holdout-page/one_cut.py replaces it (24 December 2026).
"""order.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz NUMBERS.npz : were the pieces cut one after another from one sound? Exact lengths, then place(next) = place(this) - length, modulo two points (17.64 samples)."""
import sys, numpy as np
d = np.load(sys.argv[1]); key = np.load(sys.argv[2], allow_pickle=True).item(); lab = np.load(sys.argv[3])["lab"]; b = np.load(sys.argv[4]); sl = np.load(sys.argv[5])["slot"]; pos = d["pos"]; G = sorted(key); n = len(G); P = 17.64
D = np.diff(pos); ok = np.isfinite(D); a, c, D = lab[:-1][ok], lab[1:][ok], D[ok]; X = np.zeros((len(D)+1, 2*n)); X[np.arange(len(D)), a] = 1; X[np.arange(len(D)), n+c] += 1; X[np.arange(len(D)), n+a] -= 1; X[-1, n:] = 1
s, _, rk, _ = np.linalg.lstsq(X, np.r_[D, 0], rcond=None); L, of = s[:n], s[n:]; r = D-X[:-1]@s; print("rank %d of %d; distances explained to %.3f samples (99%%: %.3f)" % (rk, 2*n, r.std(), np.quantile(abs(r), .99)))
ph = np.array([(b["place"][g]*8.82/24+(sl[g] % 2)*8.82-of[g]) % P for g in G]); wrap = lambda x: (x+P/2) % P-P/2; nm = [key[g] for g in G]; I = {k: g for g, k in key.items()}
M = np.array([[abs(wrap(ph[y]-ph[x]+L[x])) for y in G] for x in G])
for k in sorted(nm): g = I[k]; o = np.argsort(np.where(np.arange(n) == g, 99, M[g])); print("%r length %.2f, place %.2f; following piece fits: %s" % (k, L[g], ph[g], "  ".join("%r %.2f" % (nm[j], M[g, j]) for j in o[:5])))
al = "abcdefghijklmnopqrstuvwxyz"; pr = [(x, y) for x, y in zip(al, al[1:]) if x in I and y in I]; m = np.array([M[I[x], I[y]] for x, y in pr]); print("\nalphabet, pairs of neighbours:", " ".join("%s%s %.2f" % (x, y, v) for (x, y), v in zip(pr, m))); print("under 0.5 sample: %d of %d, median %.2f" % ((m < .5).sum(), len(m), np.median(m)))
up = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; p2 = [(x, y) for x, y in zip(up, up[1:]) if x in I and y in I]+[("z", "A")]; print("capitals:", " ".join("%s%s %.2f" % (x, y, M[I[x], I[y]]) for x, y in p2))
rng = np.random.default_rng(5); q = [I[x] for x in al if x in I]; h = []; med = []
for _ in range(10000): z = rng.permutation(q); f = dict(zip(q, z)); w = np.array([M[f[I[x]], f[I[y]]] for x, y in pr]); h.append((w < .5).sum()); med.append(np.median(w))
print("luck, 10,000 orders of the same pieces: at most %d of %d under 0.5, median of the medians %.2f, lowest %.2f" % (max(h), len(m), np.median(med), min(med)))
print("\nplace of each letter against an unbroken cut from 'a' (j and x taken as 44,106 long), samples, modulo 17.64:")
run = 0.; o = []
for k in al:
    if k in I: o.append((k, wrap(ph[I[k]]-ph[I["a"]]+run), n and L[I[k]]))
    run += round(L[I[k]]) if k in I else 44106
print("  ".join("%s %+.2f" % q[:2] for q in o))
