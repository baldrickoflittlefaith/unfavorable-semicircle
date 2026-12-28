"""dual_look.py OUTDIR: DUAL 0 and BELT 16: what are the events, and is the second saved copy the same? Added after the events were seen."""
import sys; sys.path.insert(0, "analysis/mnat-round9"); from minus import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
J = [("*DUAL 0*", 0, 249, 970.2930177), ("*DUAL 0*", 0, 357, 544.0783845), ("*DUAL 0*", 0, 572, 544.0783845), ("*BELT 16*", 0, 70, 33.0650696)]
fig, ax = plt.subplots(4, 3, figsize=(20, 18))
for r, (f, ch, t, D) in zip(ax, J):
    a = load(f, ch, t, 10); b = load(f, ch, t+D-.05, 10.1); c = correlate(b, a, "valid", "fft"); i = int(np.argmax(np.abs(c))); b = b[i:i+len(a)]; A, B = spec(a), spec(b); pw = lambda Z: np.abs(Z)**2; k = np.ones(A.shape[1], bool)
    for _ in range(4): H = (A[:, k]*B[:, k].conj()).sum(1)/(pw(B[:, k]).sum(1)+1e-12); R = A-H[:, None]*B; rv = pw(R)[28:316].sum(0); k = rv <= np.quantile(rv, .67)
    p = lambda Z: 10*np.log10(pw(Z[28:316]).sum(0)+1e-20); hot = p(R) > np.median(p(R))+8; print(f, t, "power in the voice band where the rest is high: one playing %.1f, other %.1f, rest %.1f; elsewhere %.1f, %.1f, %.1f dBFS" % tuple(np.median(v[h]) for h in (hot, ~hot) for v in (p(A), p(H[:, None]*B), p(R))))
    for x, Z, n in zip(r, (A, H[:, None]*B, R), ("one playing", "the other", "rest")): x.imshow(20*np.log10(np.abs(Z[:300])+1e-9), origin="lower", aspect="auto", extent=(t, t+10, 0, 3226), vmin=-95, vmax=-30, cmap="gray"); x.set_title(f+" "+n)
plt.tight_layout(); plt.savefig(sys.argv[1]+"/dual.png", dpi=55)
