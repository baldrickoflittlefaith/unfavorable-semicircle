"""rest.py RECORD > rest.txt : step 0. The record taken away with one steady filter, then with a mask for it and its lowered copy; writes layer.npz (scratch folder) for the other steps."""
from base import *; import sys; sys.path.insert(0, "analysis/retio-page"); import check
S = sys.argv[2]; a, b = load(sys.argv[1]); f, t, X = spec(a); _, _, Y = spec(b); _, _, Y8 = spec(lowered(b)); Z = subtract(X, Y)
q = (f >= 100) & (f <= 700); po = lambda V, k=slice(None): (np.abs(V[q][:, k]) ** 2).sum()
w = lambda V: (lambda A: (lambda u: u - gf(u, 12, axis=0))(A - A.mean(1, keepdims=True)))(np.log(np.abs(V if len(V) == q.sum() else V[q]) ** 2 + 1e-6)); like = lambda A, C: (A * C).sum() / np.sqrt((A * A).sum() * (C * C).sum()); WY, WY8 = w(Y), w(Y8); best = None; E1, E2 = stands(Y), stands(Y8); Zq = Z[q]; e1, e2 = E1[q], E2[q]
for d1 in (.02, .05, .1, .2, .4, 1):
    for d2 in (.02, .05, .1, .2, .4, 1):
        A = w(Zq * mask([e1, e2], (d1, d2))); c = (like(A, WY), like(A, WY8)); e = abs(c[0]) + abs(c[1])
        if best is None or e < best[0]: best = (e, d1, d2, c)
print("mask chosen: depth %.2f for the record, %.2f for the lowered copy; likeness left %+.3f and %+.3f" % (best[1], best[2], *best[3])); dd = best[1:3]
G = mask([E1, E2], dd); sh = int(10 * R / H); Gw = mask([np.roll(E1, sh, 1), np.roll(E2, sh, 1)], dd)
out = {"RETIO": X, "after the filter": Z, "after the mask": Z * G, "mask moved by 10 s (control)": Z * Gw}; first = (t < 95); last = ~first
for n, V in out.items():
    print("%-30s power kept, 100 to 700 Hz: %.0f%% (to 95 s %.0f%%, after %.0f%%)" % (n, 100 * po(V) / po(X), 100 * po(V, first) / po(X, first), 100 * po(V, last) / po(X, last)))
    A, B, B8 = w(V), WY, WY8
    for m, C in (("record", B), ("lowered copy", B8)):
        c = lambda d: (A * np.roll(C, d, 1)).sum() / np.sqrt((A * A).sum() * (C * C).sum()); far = [c(d) for d in range(sh // 2, 6 * sh, 17)]; print("    likeness of the spectrogram to the %-12s %+.3f; laid wrong %+.3f +- %.3f, so %.1f spreads" % (m, c(0), np.mean(far), np.std(far), (c(0) - np.mean(far)) / np.std(far)))
for n in ("after the filter", "after the mask"): check.pitches(inv(out[n], len(a)), b, 0, n)
np.savez(S + "/layer.npz", f=f, t=t, Z=Z.astype("c8"), G=G.astype("f4"), Gw=Gw.astype("f4"), Y=Y.astype("c8"))
