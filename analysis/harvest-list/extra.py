"""Test 3 of CHECKS.txt: squares that a flat sheet does not have. PYTHON -B analysis/harvest-list/extra.py WORK flat|relief (HARVEST is shown by both)"""
import sys; sys.path.insert(0, "analysis/harvest-list")
import numpy as np, core as C, sim, slab
from scipy.ndimage import gaussian_filter
from squares import pixels
rng = np.random.default_rng(7)
def falls(p, g=None):
    g = g or C.cube(C.squares(p)[0][:45])[0]; Q = C.squares(p)[0]; B = C.boxes(Q, g); d = []; c = []
    for b in B: k = [C.place(C.FULL, b[s:s + 29], 36.) for s in (0, 86)]; d.append(k[0][0] - k[1][0] + 86)
    miss = np.mean([C.place(C.FULL, b, 36.)[1] for b in B[:45]]); return np.array(d), miss, g
def count(d): return int(((d >= 4) & (d <= 60)).sum()), int(((d <= -4) & (d >= -60)).sum()), int((np.abs(d) <= 3).sum())
def show(tag, d, miss):
    out = []
    for nm, r in (("lower", d[:45]), ("upper", d[46:])): f, u, l = count(r); m = r[np.abs(r) <= 60]; out.append("%s: %d fall, %d rise, %d level; middle fall %.0f" % (nm, f, u, l, np.median(m))); ok = f >= .5 * (f + u + l) and f >= 4 * u
    print(tag, "|", " | ".join(out), "| miss %.2f | mark in the upper sheet %s" % (miss, "met" if ok else "missed"), flush=True); return [count(d[:45]), count(d[46:])], ok
if __name__ == "__main__":
    p = pixels()[629:699].astype(np.float32); d, m, g = falls(p); show("HARVEST", d, m); print("falls:", d.tolist())
    T = []; k = 0
    for part in ("01" if sys.argv[2] == "flat" else ""):
        z = np.load(C.W + "/planted%s.npz" % part)
        for i in z["info"]:
            if i[1] == "varied": continue
            x = z["x" + i[0]].astype(np.float32); d, m, _ = falls(x); T.append(show("flat, %s %s" % (i[1], i[0]), d, m)[0])
            if k % 3 == 0:
                s = 1.3
                while True:
                    y = x.copy(); y[..., :2] += np.repeat(rng.normal(0, s, (70, 50, 2)), 14, 1); y = np.round(y).clip(0, 255).astype(np.float32); d, m, _ = falls(y)
                    if m >= 19.76: break
                    s *= 1.25
                show("   the same with slow errors of %.1f levels" % s, d, m)
            k += 1
    if T: T = np.array(T); print("30 flat sheets, both parts: %d of %d counted rows fall (%.1f%%), %d rise" % (T[..., 0].sum(), T.sum(), 100 * T[..., 0].sum() / T.sum(), T[..., 1].sum()))
    for sp in (.3, .3, .3, .6, .6, .6) if sys.argv[2] == "relief" else ():
        def field(): f = gaussian_filter(rng.normal(size=(300, 300)), 12, mode="wrap"); f = (f - f.mean()) / f.std() * sp; return lambda r, c, f=f: f[(np.asarray(r) * 2 + 20).astype(int).clip(0, 299), (np.asarray(c) * 2 + 20).astype(int).clip(0, 299)]
        a, b = field(), field(); L = sim.listed(lambda r, c: 9.2 + a(r, c), lambda r, c: 11.3 + b(r, c)); q, D = sim.rows(L); x = sim.video(q, C.W, 16, "extra")[0].astype(np.float32); d, m, _ = falls(x); print("   list of %d squares, step %d" % (len(L) // 6, D)); show("relief, spread %.1f level" % sp, d, m)
