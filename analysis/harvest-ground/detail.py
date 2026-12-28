"""The additions to step 1 in CHECKS.txt: C-RULE, A-LAYERS, A-PATCH, NOISE and POWER."""
import sys, numpy as np, lib
from scipy import ndimage as N
from surface import share
rng = np.random.default_rng(2)
def pieces(q):
    m = np.stack([N.median_filter(q[:, i], 9, mode="nearest") for i in (0, 1)], 1)
    cut = np.flatnonzero(np.abs(np.diff(m, axis=0)).max(1) >= 10) + 1; e = np.r_[0, cut, len(q)]
    return [(a, b) for a, b in zip(e[:-1], e[1:]) if b - a >= 100]
def pairs(q, a, b):
    P = q[a:b, :2]; i, j = np.triu_indices(b - a, 51); k = (np.abs(P[i] - P[j]).max(1) <= 1); return i[k], j[k]
def patch(q, H, PC, IJ, n):
    "share over all pieces, and the highest of n exchanges of blocks of 25"
    def one(h):
        num = den = 0
        for (a, b), (i, j) in zip(PC, IJ):
            if len(i) == 0: continue
            x = h[a:b]; num += (b - a) * ((x[i] - x[j]) ** 2).mean() / 2; den += (b - a) * x.var()
        return 1 - num / den, np.sqrt(num / sum(b - a for (a, b), (i, j) in zip(PC, IJ) if len(i)))
    real, noise = one(H); ctl = []
    for _ in range(n):
        h = H.copy()
        for a, b in PC:
            m = (b - a) // 25; h[a:a + 25 * m] = H[a:a + 25 * m].reshape(m, 25)[rng.permutation(m)].ravel()
        ctl.append(one(h)[0])
    return real, noise, max(ctl)
C = lib.candidates()
def main():
    q, row = C["C_rectangle"]; o = np.argsort(q, 1, kind="stable"); s = np.sort(q, 1); d = s[:, 0] - (.14 * s[:, 2] + 7.8)
    P = np.stack([s[:, 2], s[:, 1] + 300 * (o[:, 2] * 3 + o[:, 0])], 1); a = share(P, d, row, rng)
    print(f"C-RULE: {a[0]} pixel pairs in {a[1]} pairs of rows, noise {a[2]:.2f}, whole {a[3]:.2f}, SHARE {a[4]:.3f}, highest of 1000 exchanges {a[5]:.3f}")
    k = np.abs(d) <= 6; a = share(P[k], d[k], row[k], rng)
    print(f"C-RULE TRIMMED, {(~k).sum()} pixels left out: {a[0]} pixel pairs in {a[1]} pairs of rows, noise {a[2]:.2f}, whole {a[3]:.2f}, SHARE {a[4]:.3f}, highest of 1000 exchanges {a[5]:.3f}")
    q, row = C["A_dark_bands"]
    for nm, k in (("630-674", row <= 674), ("676-699", row >= 676)):
        a = share(q[k][:, :2], q[k][:, 2].astype(float), row[k], rng, least=2)
        print(f"A-LAYERS rows {nm}: {a[0]} pixel pairs in {a[1]} pairs of rows, noise {a[2]:.2f}, whole {a[3]:.2f}, SHARE {a[4]:.3f}, highest of 1000 exchanges {a[5]:.3f}")
    PC = pieces(q); IJ = [pairs(q, a, b) for a, b in PC]; B = q[:, 2].astype(float)
    r = patch(q, B, PC, IJ, 1000)
    print(f"A-PATCH: {len(PC)} pieces, {sum(b - a for a, b in PC)} pixels; noise {r[1]:.2f}, SHARE {r[0]:.3f}, highest of 1000 exchanges {r[2]:.3f}")
    same = (np.diff(q[:, :2], axis=0) == 0).all(1); dB = np.diff(B)[same]; ns = np.sqrt((dB ** 2).mean() / 2)
    print(f"NOISE: {same.sum()} neighbours with the same red and green, noise of blue {ns:.2f}; blue the same in {np.mean(dB == 0):.3f}")
    if len(sys.argv) > 1: return
    import dem
    for noise in (ns, 1.5):
        S = []; 
        for la, lo, s, w in dem.places(100):
            h = w[127 - q[:, 1].clip(0, 127), q[:, 0].clip(0, 127)]; h = (h - h.mean()) / max(h.std(), 1e-6) * B.std() + B.mean()
            h = np.round(h + rng.normal(0, noise, len(h)))
            v = q.copy(); v[:, :2] = np.round(q[:, :2] + rng.normal(0, .8, (len(q), 2))).clip(0, 255)
            a = share(v[:, :2], h, row, rng, n=200); b = patch(v, h, PC, [pairs(v, *x) for x in PC], 50); S.append((a[4], a[4] >= .5 and a[4] > a[5], b[0], b[0] >= .5 and b[0] > b[2])); print(len(S), np.round(S[-1], 3), file=sys.stderr, flush=True)
        S = np.array(S); print(f"POWER, noise {noise:.2f}: whole bands pass {int(S[:, 1].sum())} of {len(S)}, SHARE middle {np.median(S[:, 0]):.3f}, lowest {S[:, 0].min():.3f}; patches pass {int(S[:, 3].sum())}, middle {np.median(S[:, 2]):.3f}")
main()
