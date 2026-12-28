"""How bright are green and blue where red is bright?  Uses the bars only, no box edges.
If u8 (u19) is at least t, its bar limit goes above t-1 in a known share of pixels, set by the even-random fillers.  Observed share / that share = share of pixels with a value of at least t."""
import numpy as np, sys
from window import RULE
T = sys.argv[1]; rng = np.random.default_rng(1); M = 2000000; f = rng.integers(1, 39, (39, M), dtype=np.int8); f[:2] = 38; ref = {}
for i in (8, 19):
    f2 = f.copy(); f2[i] = 38; f2[3] = 38; f2[8 if i == 19 else 19] = 38
    ref[i] = np.max([f2[w].min(0) for w in RULE if i in w], 0)
for n in ("brother", "rate", "belt"):
    L = np.fromfile(f"{T}/{n}.low", "u1").reshape(-1, 37).astype(int); r = L[:, 1]
    for name, m in (("red 38", r == 38), ("red 31-37", (r > 30) & (r < 38)), ("red 16-30", (r > 15) & (r < 31)), ("red 6-15", (r > 5) & (r < 16))):
        if m.sum() < 100: continue
        out = []
        for i in (8, 19):
            for t in (6, 10, 15, 20, 25, 30, 34):
                e = (ref[i] >= t).mean() * m.sum(); o = (L[m, i - 2] >= t).sum()
                if e > 8: out.append(f"u{i}>={t}: {o / e:.2f}+-{max(o, 1) ** .5 / e:.2f}")
        print(n, name, m.sum(), " ".join(out))
