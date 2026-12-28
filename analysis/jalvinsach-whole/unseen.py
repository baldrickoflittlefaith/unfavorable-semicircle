"Is the sharp streak there in dots that had no part in finding the shifts?   PY -B analysis/jalvinsach-whole/unseen.py > .../unseen.txt"
import sys, io, contextlib; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back2 import *
bk = lambda Z, d: np.stack([np.roll(z, -k) for z, k in zip(Z, d)]); mid = -.0016 * rows ** 2 + 1.2579 * rows + 74.1; ds = np.arange(1000)[None] - mid[:, None]; r = (rows >= 45)[:, None]; P = {"streak, within 10": abs(ds) <= 10, "dark band left, -60 to -35": (ds >= -60) & (ds <= -35), "dark band right, 35 to 60": (ds >= 35) & (ds <= 60)}
for i in (1, 2, 3):
    A = np.random.default_rng(i).random((249, 1000)) < .5
    with contextlib.redirect_stdout(io.StringIO()): e, _ = work2(X * A, {k: int(s0[k]) for k in range(43)}, 10, 6, starts=2)
    B = X * ~A; n = B[0] + B[1]; v = B.sum(0); print(f"division {i}, dots per 100 pixels in the unseen half, as they stand and put back:", "; ".join(f"{k}: {100*n[q&r].sum()/v[q&r].sum():.1f}, {100*bk(n,e)[q&r].sum()/bk(v,e)[q&r].sum():.1f}" for k, q in P.items()))
