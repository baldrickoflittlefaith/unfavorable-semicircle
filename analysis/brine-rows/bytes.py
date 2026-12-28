"""bytes.py SOUNDS FILTER OUT: every BRINE sound turned into bytes with the filter learned on BRINE 0 (learn.py). OUT/N.npy, 900,000 values each, not rounded."""
import sys, pathlib, numpy as np; sys.path.insert(0, "."); from lay import *
D, w, O = pathlib.Path(sys.argv[1]), np.load(sys.argv[2]), pathlib.Path(sys.argv[3]); O.mkdir(exist_ok=True)
for n in range(16):
    u = undo(np.load(D/f"{n}.npy"), w).astype("f4"); np.save(O/f"{n}.npy", u); u = u[500:899000]; print(n, "hundredths 0.1, 1, 10, 50, 90, 99, 99.9:", np.percentile(u, [.1, 1, 10, 50, 90, 99, 99.9]).round().astype(int).tolist())
