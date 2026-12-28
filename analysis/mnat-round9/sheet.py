"""sheet.py OUTDIR PNG: the highest, lowest and mean maps of test 2 as one sheet, each stretched from its 1st to its 99.5th percentile."""
import sys, glob, pathlib, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
F = [f for f in sorted(glob.glob(sys.argv[1]+"/stack/*.npz")) if "PLANT" not in f]; k = 5; r = -(-len(F)//k); fig, ax = plt.subplots(r, 3*k, figsize=(3*k*1.35, r*1.55)); ax = ax.ravel(); [a.axis("off") for a in ax]
for i, f in enumerate(F):
    d = np.load(f)
    for j, n in enumerate(("hi", "lo", "me")):
        m = d[n][2:-2, 2:-2].astype(float); lo, hi = np.percentile(m, (1, 99.5)); a = ax[i*3+j]; a.imshow(np.clip((m-lo)/max(hi-lo, 1e-6), 0, 1), interpolation="nearest"); a.set_title((pathlib.Path(f).stem[:20]+" " if j == 0 else "")+n, fontsize=6)
plt.tight_layout(pad=.2); plt.savefig(sys.argv[2], dpi=100)
