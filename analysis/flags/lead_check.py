"""Lead's check: is the lowest of red, green and blue fixed by the highest in HARVEST's rectangle, and is that unusual? The same line fit in the rectangle, in the rest of HARVEST, and in the lists of 3D points cut to 74 values a row, 99 rows, at 300 places each. Only places whose highest value varies as widely (spread over 30 levels; the rectangle has about 50) can be compared."""
import numpy as np, glob
rng = np.random.default_rng(3)
def off(p):
    p = p.reshape(-1, 3).astype(float); a, b = p.max(1), p.min(1)
    if a.std() < 30: return None
    m, c = np.polyfit(a, b, 1); r = b - (m * a + c); k = np.abs(r) < 3 * r.std() + 1e-9; m, c = np.polyfit(a[k], b[k], 1); return np.std(b[k] - m * a[k] - c), m, c, a.std()
H = np.fromfile("viewer/composites/one-offs/harvest.rgb", "u1"); W = 700; H = H.reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; print("HARVEST", H.shape, "without the repeats, one frame in 15"); q = off(H[41:136, 39:107]); print("rectangle: off the line by %.2f levels, lowest = %.3f x highest + %.1f, spread of the highest %.1f" % q)
o = [z[0] for z in (off(H[y:y + 95, x:x + 68]) for y, x in zip(rng.integers(140, len(H) - 95, 300), rng.integers(0, W - 68, 300))) if z]; print("300 other places in HARVEST: least %.2f, middle %.2f" % (min(o), np.median(o)))
for f in sorted(glob.glob("viewer/composites/one-offs/*.rgb") + glob.glob("viewer/composites/series/*-0.rgb")):
    n = f.split("/")[-1][:-4]
    if n not in ("dual", "stem", "breadth", "diagonal", "cullet", "point", "dual-0", "locus-0", "slim-0", "fend-0", "root"): continue
    x = np.fromfile(f, "u1"); x = x[:len(x) // 3 * 3].reshape(-1, 3); L = 68 * 95; v = [z[0] for z in (off(x[i:i + L]) for i in rng.integers(0, len(x) - L, 300)) if z]; print(f"{n:10s} {len(v)} of 300 stretches wide enough" if not v else f"{n:10s} {len(v)} of 300 stretches wide enough: least {min(v):.2f}, middle {np.median(v):.2f}")
