"""1b: every block against every other, both directions, each side.   PY equal.py WORK > equal.txt ; pairs.tsv (likeness 0.7 or more)"""
from common import *; from scipy.signal import butter, sosfiltfilt, resample_poly
q = 4410; n = int(B * q) - 60; so = butter(4, (60, 2000), "band", fs=q, output="sos"); out = open(H + "/pairs.tsv", "w"); print("side offset k j dir likeness lag_ms", file=out)
for side in (0, 1):
    x = resample_poly(np.array(A[:, side], float), 1, 10); x = sosfiltfilt(so, x)
    def blk(off, lag=0., back=False):
        t = P0 + (np.arange(NB)[:, None] + off) * B; e = (30 + np.arange(n)[None]) / q + lag; t = t + (B - e if back else e); v = np.interp(t.ravel() * q, np.arange(len(x)), x).reshape(NB, n); return (v / np.sqrt((v ** 2).sum(1) + 1e-9)[:, None]).astype("f4")
    for off in (0., 1 / 3):
        Y = blk(off); 
        for d in (1, -1):
            M = np.full((NB, NB), -1, "f4"); G = np.zeros((NB, NB), "i1")
            for L in range(-22, 23):
                S = Y @ blk(0., L / q, d < 0).T; g = np.abs(S) > np.abs(M) if False else S > M; M[g] = S[g]; G[g] = L
            if d > 0 and off == 0: np.fill_diagonal(M, -1)
            i, j = np.nonzero(M >= .7)
            if off == 0:
                for a, b in zip(i, j): print("LR"[side], 0, a, b, d, f"{M[a, b]:.3f}", f"{G[a, b] / q * 1000:.1f}", file=out)
            print("LR"[side], "blocks from the place" if off == 0 else "blocks a third later", "forwards" if d > 0 else "turned", *[f"blocks with a twin at {z} or more: {(M.max(1) >= z).sum()}" for z in (.7, .8, .9, .95)], flush=True)
