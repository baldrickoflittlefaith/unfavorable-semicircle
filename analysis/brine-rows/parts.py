"""parts.py TABLE: the parts of BRINE that are libcef.dll, from whole.py's table for the public build 3.2272.32 (pieces of 256 every 1,024). Prints each part: where, share of pieces found, place in that build at both ends."""
import sys, numpy as np
t = np.load(sys.argv[1]); P = [(13, 0, 470800), (13, 470800, 9e5), (5, 386800, 9e5), (11, 0, 737000), (15, 236900, 9e5), (2, 0, 9e5), (7, 0, 9e5), (12, 532200, 9e5), (3, 0, 379000), (10, 0, 350000), (1, 0, 9e5), (8, 0, 9e5), (0, 105500, 355500), (5, 0, 386800), (11, 737000, 9e5), (6, 0, 9e5)]; a = b = 0
for n, s, e in P:
    q = t[(t[:, 0] == n) & (t[:, 1] >= s) & (t[:, 1]+256 <= e)]; g = q[(q[:, 2] >= .8) & (q[:, 3] < 41.5e6)]; l = np.median((g[:, 3]-g[:, 1])[:15]), np.median((g[:, 3]-g[:, 1])[-15:]); a += len(g); b += len(q)
    print(f"BRINE {n:2d} {s/5000:6.1f} to {e/5000:6.1f} s | {len(g)/len(q)*100:5.1f}% of {len(q)} pieces at 0.8 or more; reversed file {np.mean(q[:, 4] >= .8)*100:.1f}% | place in the public build about {s+l[0]:10.0f} to {e+l[1]:10.0f}")
print(f"all: {a/b*100:.1f}% of {b} pieces")
