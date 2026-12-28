"""FOND lines with one pass undone, beside a control.   nice PY -B analysis/sharpened/fond.py FOLDERS_WITH_PHOTOGRAPHS"""
from restore import *
a = real()["FOND lines"][0]; b = np.stack([undo(a[..., c], F["9/-1"]) for c in range(3)], 2); r = [np.corrcoef(x[:-1].ravel(), x[1:].ravel())[0, 1] for x in (a, b)]
w = q8(photos(sys.argv[1:])[("coffee", 1)][:228, :112]); print("FOND lines, likeness of rows next to each other: as it is %.3f, undone %.3f; spread %.1f, %.1f" % (*r, a.std(), b.std()))
u = np.stack([undo(w[..., c], F["9/-1"]) for c in range(3)], 2); r = [np.corrcoef(x[:-1].ravel(), x[1:].ravel())[0, 1] for x in (w, u)]; print("control, an untouched photograph with the same step: %.3f, %.3f" % tuple(r))
