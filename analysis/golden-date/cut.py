"""cut.py OUT : measured less model beside places where the wave was cut off, on known places only (filter B12, which did not use them)."""
import sys; from line import *; from variants import make; OUT = sys.argv[1]
D, m = make("B12", OUT); K, S = m.fit(D, [np.ones(len(X), bool)]*2, D.w); D0 = load(OUT); Z = D0.Z; M = D0.V@K.T+S; reg = np.where(D.T[:, None] == 0, REG[0][None], REG[1][None])
for nm, cut in (("upper", Z >= 250.5), ("lower", Z <= 2)):
    for side in (1, -1):
        d = np.full(Z.shape, 99); 
        for i in range(len(Z)):
            c = np.flatnonzero(cut[i]); x = np.arange(Z.shape[1])
            if len(c): q = (x[:, None]-c[None])*side; q[q <= 0] = 99; d[i] = q.min(1)
        print(nm, "cut-off, places", "after" if side > 0 else "before", ":", " ".join("%.1f: %+.2f (%.2f)" % (j/3, (Z-M)[u].mean(), (Z-M)[u].std()) for j in range(1, 10) for u in [(d == j) & reg & D0.ok & (abs(Z-M) < 15)]))
over = (M > 256) & reg; print("model over 256: measured mean %.1f sd %.1f; model under 0: measured mean %.2f sd %.2f" % (Z[over].mean(), Z[over].std(), Z[(M < -1) & reg].mean(), Z[(M < -1) & reg].std()))
