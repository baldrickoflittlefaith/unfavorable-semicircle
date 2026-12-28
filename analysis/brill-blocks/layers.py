"""All lines of twins, weak ones too: mean likeness of 5 neighbouring blocks.   PY layers.py WORK > layers.txt"""
from common import *; from scipy.signal import butter, sosfiltfilt, resample_poly; from scipy.ndimage import uniform_filter1d
q = 4410; n = int(B * q) - 60; so = butter(4, (60, 2000), "band", fs=q, output="sos"); X = [sosfiltfilt(so, resample_poly(np.array(A[:, s], float), 1, 10)) for s in (0, 1)]
def blk(x, off, back=False):
    e = (30 + np.arange(n)[None]) / q; t = P0 + (np.arange(NB)[:, None] + off) * B + (B - e if back else e); v = np.interp(t.ravel() * q, np.arange(len(x)), x).reshape(NB, n); v = np.diff(v, axis=1); return (v / np.sqrt((v ** 2).sum(1) + 1e-9)[:, None]).astype("f4")
def lines(M, d):
    """mean along the direction d over 5 blocks"""
    O = np.zeros_like(M); S = M if d > 0 else M[:, ::-1]
    for o in range(-NB + 5, NB - 4): v = np.diagonal(S, o); w = uniform_filter1d(v, 5, mode="nearest"); i = np.arange(len(v)); O[i + max(0, -o), i + max(0, o)] = w
    return O if d > 0 else O[:, ::-1]
if __name__ == "__main__":
    for s in (0, 1):
        Y0 = blk(X[s], 0); YB = blk(X[s], 0, True); Y3 = blk(X[s], 1 / 3)
        C = {d: Y3 @ (Y0 if d > 0 else YB).T for d in (1, -1)}; lim = max(lines(C[d], d).max() for d in C); lim999 = max(np.sort(lines(C[d], d).ravel())[-300] for d in C); print("LR"[s], f"highest mean of five, a third of a block off: {lim:.3f}; 300th highest {lim999:.3f}")
        for d in (1, -1):
            M = Y0 @ (Y0 if d > 0 else YB).T
            if d > 0: 
                for h in range(-1, 2): i = np.arange(max(0, -h), NB - max(0, h)); M[i, i + h] = 0
            O = lines(M, d); i, j = np.nonzero(O > max(lim, .2)); g = {}
            for a, b in zip(i, j):
                if a < b: g.setdefault(b - a if d > 0 else a + b, []).append((a, M[a, b]))
            for m, v in sorted(g.items(), key=lambda z: z[1][0][0]):
                r = []
                for a, z in v:
                    if r and a - r[-1][1] <= 4: r[-1][1] = a; r[-1][2].append(z)
                    else: r.append([a, a, [z]])
                for a, b, z in r:
                    if b - a >= 3: print("LR"[s], "forwards moved by" if d > 0 else "turned   sum", m, f": {a}-{b} and {(a + m if d > 0 else m - a)}-{(b + m if d > 0 else m - b)}, likeness {np.mean(z):.2f}")
