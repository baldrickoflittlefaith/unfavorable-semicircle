"""show.py FILE.npz ... : the best windows of each soundtrack"""
import sys, numpy as np
for p in sys.argv[1:]:
    z = np.load(p); print(str(z["f"]).split("/")[-1], "tonal windows", {N: int(z["h%d_0_W" % N].sum()) for N in (4096, 32768, 262144)})
    for N in (4096, 32768, 262144):
        for d in (0, 1):
            t = z["t%d_%d" % (N, d)]; t = t[np.argsort(-t[:, 2])][:6 if d == 0 else 2]
            for r in t: print("  %6d %s  %9.2f s side %d W %.3f %+d rate %8.2f S %.3f standing %d of %d" % (N, "backw" if d else "forw ", *r[:3], r[3], *r[4:8]))
