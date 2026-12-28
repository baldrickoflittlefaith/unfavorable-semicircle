"""Would a list still be seen after pixels were dropped? Marks in CHECKS.txt, 7."""
import numpy as np
from lists import raw, C
from coherent import base, step, look
for n, m in (("one-offs/cullet", 6), ("one-offs/stem", 6), ("series/slim-1", 3)):
    x = raw(C + n + ".rgb")
    for r in (1., 31 / 30, 38 / 30, 55.5 / 30):
        i = np.floor(np.arange(int(len(x) / r)) * r).astype(int); N = min(len(i), 49342); y = x[i[:N]]; best = max((p, c, s, k) for s, v in base(y).items() for k in (1, 2, 3) for q, p, c in look(step(v, k)[0], r) if q == m)
        print(f"{n}, {r * 30:.1f} made, 30 shown, first {N} frames: ratio {best[0]:.0f}, highest neighbour {best[1]:.1f} ({best[2]}, {best[3]} apart)")
