"""Test 3b of CHECKS.txt: the joins band by band and loop by loop.   PY -B belt19b.py > belt19b.txt"""
from belt19 import *
BANDS = [(100, 1000), (1000, 3000), (3000, 5000), (5000, 7000), (7000, 9000), (9000, 11000), (11000, 15000)]; L = 4.54526; OV = .0552
def band(x, b): return sosfiltfilt(butter(6, b, "bandpass", fs=R, output="sos"), x)
W = {}
for i in (4, 14, 15, 9, 2): w = dec(folder + "/⊕BELT %d.mp4" % i); W[i] = (w[:60 * R].astype(float), w[-60 * R:].astype(float)); del w
def near(q, x, t, w=.004):
    """likeness of q with x at second t, best within w"""
    a = int((t - w) * R); y = x[max(0, a):a + len(q) + int(2 * w * R)]
    return float(slide(q, y).max()) if a >= 0 and len(y) > len(q) else np.nan
print("\n3b. B's seconds 0.3 to 3.3 laid on A at k loops before the place where B would go on (overlap 55.2 ms; for 15 to 9 the 1,831.2 ms is tried too). Then A's own last 3 s laid on A k loops earlier, and B's first on B k loops later: how much the band repeats at all")
for a, b, o in ((4, 14, OV), (14, 15, OV), (15, 9, OV), (15, 2, 1.3002)):
    for c in (0, 1):
        print("  %d to %d %s" % (a, b, "left" if c == 0 else "right"))
        for lo, hi in BANDS:
            x, y = band(W[a][1][:, c], (lo, hi)), band(W[b][0][:, c], (lo, hi)); E = len(x) / R; q = y[int(.3 * R):int(3.3 * R)]; r = [near(q, x, E - o + .3 - k * L) for k in range(1, 9)]; k0, v, s = best(q, x[-45 * R:]); e = x[int((E - 3.5) * R):int((E - .5) * R)]; r2 = [near(e, x, E - 3.5 - k * L) for k in range(1, 9)]; r3 = [near(q, y, .3 + k * L) for k in range(1, 9)]
            far = (45 * R - k0) / R + .3 - o; print("    %5d-%5d Hz | join, k = 1 to 8: %s | best anywhere in 45 s %.2f, %+.1f ms from whole loops (second %.2f) | A in itself %s | B in itself %s" % (lo, hi, " ".join("%.2f" % v for v in r), v, ((far + L / 2) % L - L / 2) * 1000, s, " ".join("%.2f" % v for v in r2), " ".join("%.2f" % v for v in r3)), flush=True)
