"""Step 1 of CHECKS.txt: do the colours of a candidate form a surface, one height for each position?"""
import numpy as np, lib
def share(P, H, row, rng, n=1000, least=20):
    # table of height sums per (position, row); neighbours within 1 level
    rows, ri = np.unique(row, return_inverse=True); R = len(rows)
    cnt = {}; 
    key = P[:, 0] * 4096 + P[:, 1]; from collections import defaultdict
    cell = defaultdict(list)
    order = np.lexsort((ri, key)); k, r, h = key[order], ri[order], H[order]
    cut = np.flatnonzero((np.diff(k) != 0) | (np.diff(r) != 0)) + 1
    for a, b in zip(np.r_[0, cut], np.r_[cut, len(k)]): cell[k[a]].append((r[a], b - a, h[a:b].sum(), (h[a:b] ** 2.).sum()))
    # for each pair of rows: number, sum of squared differences, sum of differences
    N = np.zeros((R, R)); S2 = np.zeros((R, R)); D = np.zeros((R, R))
    for kk, L in cell.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                M = cell.get(kk + 4096 * dx + dy)
                if not M: continue
                for r1, n1, s1, q1 in L:
                    for r2, n2, s2, q2 in M:
                        if r2 > r1: N[r1, r2] += n1 * n2; S2[r1, r2] += n2 * q1 + n1 * q2 - 2 * s1 * s2; D[r1, r2] += s1 * n2 - s2 * n1
    ok = N > 0; pairs = int(N.sum()); np_ = int(ok.sum())
    if pairs < 1000 or np_ < least: return pairs, np_, np.nan, np.nan, np.nan, np.nan
    mean = np.array([H[ri == i].mean() for i in range(R)]); i1, i2 = np.nonzero(ok)
    msd = S2[ok] / N[ok]; d = D[ok] / N[ok]; whole = H.var(); within = msd - d ** 2  # part that an exchange of row heights leaves alone
    real = 1 - msd.mean() / 2 / whole
    rest = d - (mean[i1] - mean[i2])     # difference beyond the row means stays with the pair
    ctl = []
    for _ in range(n):
        m = mean[rng.permutation(R)]; ctl.append(1 - (within + (m[i1] - m[i2] + rest) ** 2).mean() / 2 / whole)
    return pairs, np_, np.sqrt(msd.mean() / 2), np.sqrt(whole), real, max(ctl)
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for name, (q, row) in lib.candidates().items():
        near = ((q <= 12) | (q >= 243)).all(1).mean()
        print(f"{name}: {len(q)} pixels, {len(np.unique(q, axis=0))} colours, on the corners {near:.3f}")
        if len(q) > 60000:
            keep = np.sort(rng.choice(len(q), 60000, replace=False)); q, row = q[keep], row[keep]
        for h in (2, 1, 0):
            o = [i for i in range(3) if i != h]
            a = share(q[:, o], q[:, h].astype(float), row, rng)
            print(f"   height {'RGB'[h]}: {a[0]} pixel pairs in {a[1]} pairs of rows, noise {a[2]:.2f}, whole {a[3]:.2f}, SHARE {a[4]:.3f}, highest of 1000 exchanges {a[5]:.3f}")
