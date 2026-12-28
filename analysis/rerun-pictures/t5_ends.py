"Test 5: pure black and pure white in each separated part.   PY -B analysis/rerun-pictures/t5_ends.py WORK/all.npz"
import numpy as np, sys
z = np.load(sys.argv[1]); print("part | pixels | all three channels at 4 or less | all three at 250 or more | commonest colour (3-level steps) and its share")
for k in z.files:
    X = z[k].reshape(-1, 3); q = np.round(X / 3).astype(int) * 3; u, c = np.unique(q, axis=0, return_counts=True); i = c.argmax(); print(f"{k} | {len(X)} | {(X.max(1) <= 4).mean():.3f} | {(X.min(1) >= 250).mean():.4f} | {u[i].tolist()} {c[i] / len(X):.3f}")
