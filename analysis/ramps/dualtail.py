"""Where DUAL's tree order ends: share of steps bigger than 40 levels, by hundredth of the video, and the last stretch."""
import sys; sys.path.insert(0, __file__.rpartition("/")[0] or ".")
from solid import *
D = held([f"{SERIES}/dual-{i}.rgb" for i in range(10)], 2); s = np.abs(np.diff(D, axis=0)).max(1); j = s > 40
print("jumps over 40, first 98%%: %.4f" % j[:int(.98 * len(j))].mean()); print("last 2%, tenths:", [round(float(v.mean()), 3) for v in np.array_split(j[int(.98 * len(j)):], 10)])
t = np.flatnonzero(np.convolve(j, np.ones(200) / 200, "same") > .1); print("jumpy from", t[:1], t[-1:], "of", len(D), "last colours", D[-6:].astype(int).tolist())
