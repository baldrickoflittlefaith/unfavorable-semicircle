"""levels.py LOCK.f32 HEARTHSTONE DOOM3 : loudness of the two programs in LOCK, on the 40 OLD passages of analysis/lock-page/places.py (used before; none of the new ones)."""
import sys; from os.path import dirname, abspath; sys.path.insert(0, dirname(abspath(__file__))); from joint import *
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2)[:, 0]; f = {"H": load(sys.argv[2], 11236451), "D": load(sys.argv[3])}; r = levels(S, f, [t + 1. for t in range(50, 1650, 40)])
for t, q in zip(range(51, 1651, 40), r): print(f"{t} s  a {q[0]:.6f}  b {q[1]:.6f}  explained {q[2]:.2f}")
print("median a %.6f b %.6f explained %.2f" % tuple(np.median(r[r[:, 1] > .0002 * 0 + 1e-5], 0)))
