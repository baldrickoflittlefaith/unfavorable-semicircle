"""A second look at the third rival of measure.py, planned after GOLDEN, JALVINSACH, RAPID and CLEAN had missed mark 3.
If one list of W colours is repeated, with any errors, everything that rows share lies in the average row. When the average of each column is taken
away, nothing alike is left between neighbouring rows. Mark, set before the run: likeness at one row above 0.02 and above 20 copies with turned rows.
Run from the project folder: OMP_NUM_THREADS=1 nice python3 analysis/composites-page/fixed_list.py > analysis/composites-page/fixed_list.txt"""
import numpy as np
from measure import V, load, once, corr, turned
print("video | likeness at one row | the same without the average row | highest of 20 with turned rows")
for n, pat, f, g, w in V:
    if not w: continue
    a = np.concatenate([once(x, f, g) if f else x for x in load(pat)]).mean(1).astype(np.float64); W = int(round(w))
    col = (np.arange(len(a)) % w).astype(int); b = a - (np.bincount(col, a) / np.bincount(col))[col]
    r, t = corr(b, W), max(corr(turned(b, w), W) for _ in range(20))
    print(f"{n} | {corr(a, W):.3f} | {r:.3f} | {t:.3f} | {'yes' if r > .02 and r > t else 'NO'}", flush=True)
