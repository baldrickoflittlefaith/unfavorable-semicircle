"""Are some of the eight units of 416 faces in STEM's ball the same points sent again? Straight from the raw colours, one round at a time: nothing is turned, fitted or modelled.
  python lead_units.py    A pair of equal units differs only by noise; its distance then does not depend on the round's turn. Control: the same units slid by one face."""
import numpy as np
np.set_printoptions(precision=2, suppress=True, linewidth=150)
x = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(float); print(len(x), "frames")
G = 49032; S = 25727
for r in range(3):
    f = 42 + 6 * (G * r + S); u = x[f:f + 6 * 416 * 8].reshape(8, 416, 6, 3)
    u = np.where((u.sum(3, keepdims=True) < 30), np.nan, u); c = np.nanmedian(u, axis=2)
    d = np.array([[np.nanmedian(np.linalg.norm(c[a] - c[b], axis=1)) for b in range(8)] for a in range(8)])
    s = np.array([[np.nanmedian(np.linalg.norm(c[a][1:] - c[b][:-1], axis=1)) for b in range(8)] for a in range(8)])
    print("round", r + 1, "middle distance between units 1 to 8, in levels:"); print(d); print("  slid by one face, smallest of all pairs:", round(s.min(), 2))
