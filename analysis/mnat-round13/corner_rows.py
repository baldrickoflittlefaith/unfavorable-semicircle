"""Test 21b of CHECKS.txt, after the look at the pictures. nice PY -B analysis/mnat-round13/corner_rows.py WORK > analysis/mnat-round13/corner_rows.txt   (from the project folder)"""
import sys, numpy as np; from scipy.ndimage import maximum_filter
Y, X = np.mgrid[:512, :512]; IN = np.abs(Y - 255.5) + np.abs(X - 255.5) <= 146; B = [np.load(f"{sys.argv[1]}/brother_{k}.npy")[:262144].reshape(512, 512, 3).max(2) for k in ("WebM", "MP4")]; C = [np.roll(b, (256, 256), (0, 1)) for b in B]
only = lambda P, Q: IN & np.all([(p >= 40) & (maximum_filter(q, 3) <= 10) for p, q in zip(P, Q)], 0); a, b = only(C, B), only(B, C); print("pixels only in the corners", a.sum(), "only in the middle", b.sum())
D = {"row": Y, "column": X, "row + column": Y + X, "row - column": Y - X + 511}; lim = max(np.bincount(k[b]).max() for k in D.values()); print("most on one line in the opposite comparison:", lim)
for n, k in D.items():
    h = np.bincount(k[a], minlength=1023); g = np.bincount(k[b], minlength=1023)
    print(f"{n}: most in the corners {h.max()}, in the middle {g.max()}; named:", [(int(i), int(h[i]), f"columns {X[a & (k == i)].min()} to {X[a & (k == i)].max()}", f"lit in the corners {int((IN & (k == i) & (C[0] >= 40)).sum())}, in the middle {int((IN & (k == i) & (B[0] >= 40)).sum())}") for i in np.flatnonzero(h > lim)])
