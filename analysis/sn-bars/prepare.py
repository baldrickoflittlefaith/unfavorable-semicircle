"""Bar limits for boxes.c.  exact = some bar is tall as i's limit and no other number in that bar's window can be that small."""
import numpy as np, sys
from window import bounds, RULE, P
T = sys.argv[1]
for n in sys.argv[2:]:
    a = np.fromfile(P + n + ".col", np.uint8).reshape(50, -1).astype(int); L = bounds(a, RULE); X = np.zeros((51, a.shape[1]), bool)
    for k, w in enumerate(RULE, 2):
        hit = L[w] == a[k - 1]; one = hit.sum(0) == 1
        X[w] |= hit & one
    y = np.load(f"{T}/{n}.y.npy", mmap_mode="r"); y.tofile(f"{T}/{n}.y"); L[2:39].T.astype(np.uint8).tofile(f"{T}/{n}.low"); X[2:39].T.astype(np.uint8).tofile(f"{T}/{n}.exact")
    print(n, "share fixed by the bars alone: " + "  ".join(f"u{i} {X[i].mean():.3f}" for i in range(2, 39)))
