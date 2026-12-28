"""Q4 of CHECKS.txt. PYTHON -B analysis/harvest-bands/ground.py WORK QUALITY"""
import sys; sys.path[:0] = ["analysis/harvest-bands", "analysis/harvest-ground"]
import numpy as np, dem, sim; from squares import pixels; from scipy.ndimage import gaussian_filter as G, map_coordinates as mc, zoom, rotate
W, Qy = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(1); UP, LO = np.arange(46, 70), np.arange(0, 45)
def means(x, s): z = np.minimum(x, [255, 255, 16])[s].mean(1); return z[:, :2], z[:, 2]
def flatc(X, a, b):
    A = np.c_[X, np.ones(len(X))]; r = lambda v: v - A @ np.linalg.lstsq(A, v, rcond=None)[0]; return np.corrcoef(r(a), r(b))[0, 1]
def at(H, X): n = len(H) - 1; return mc(H, [(X[:, 1] - 3) / 114 * n, (X[:, 0] - 3) / 114 * n], order=1, mode="nearest")     # H: row = green, column = red
eight = lambda H: [np.rot90(M, k) for M in (H, H.T) for k in range(4)]
P = [w for *_, w in dem.places(100)]; P = [w for w in P if w.std() > 5]; S = [G(w, 3) for w in P]
for relief in (() if "panels" in sys.argv else (.3, 1.)):
    hit = 0; own = []; spread = []
    for i in range(20):
        H = P[i]; h = (H - H.mean()) / H.std() * relief; up = lambda r, g: 11.3 + mc(h, [(g - 3) / 114 * 127, (r - 3) / 114 * 127], order=1, mode="nearest"); up2 = lambda r, g: np.maximum(up(r, g), 10.4)
        x, _, _ = sim.video(sim.rows(sim.listed(lambda r, g: 9.2 + 0 * r, up2))[0], W, Qy, "g"); X, z = means(x, UP); c = np.array([[flatc(X, at(o, X), z) for o in eight(s)] for s in S]); hit += c.argmax() == 8 * i; own.append(c[i, 0]); spread.append(sim.stats(x)[1])
    print("POWER, relief %.1f: found %d of 20; correlation at the true place: middle %.2f, %.2f to %.2f; best wrong place usually about %.2f; spread of row means %.2f" % (relief, hit, np.median(own), min(own), max(own), np.median(np.sort(c.ravel())[-1]), np.median(spread)), flush=True)
p = pixels(); lum = p @ [.299, .587, .114]; real = pixels()[629:699]; D = {s: means(real, k) for s, k in (("lower", LO), ("upper", UP))}
pics = {"bottom panel": lum[326:627], "bottom panel, columns 1-631": lum[326:627, :631], "top left": lum[1:321, :374], "top right": lum[1:324, 374:], "whole picture": lum, "DEPTH's part": lum[1:172]}
k = 15.7; full = dem.window(dem.LAT, dem.LON, 40, 300, "lg4-40"); hh, ww = int(301 * k / 40 / 2), int(700 * k / 40 / 2); pics["ground under the bottom panel"] = full[150 - hh:150 + hh, 150 - ww:150 + ww]
for km in (11, 5): n = int(km * 500 / 40); pics["ground, %d km square" % km] = full[150 - n:150 + n, 150 - n:150 + n]
def square(A): return G(zoom(A.astype(float), (115 / A.shape[0], 115 / A.shape[1]), order=1), 5)
for nm, A in pics.items():
    r = {s: np.array([flatc(X, at(o, X), z) for o in eight(square(A))]) for s, (X, z) in D.items()}; ctl = {s: [] for s in D}
    for _ in range(500):
        n = rng.integers(min(A.shape) // 3, min(A.shape) // 1.5); a, b = rng.integers(0, A.shape[0] - n + 1), rng.integers(0, A.shape[1] - n + 1); B = square(rotate(A[a:a + n, b:b + n].astype(float), rng.uniform(0, 90), reshape=False, order=1, mode="reflect"))
        for s, (X, z) in D.items(): ctl[s].append(max(abs(flatc(X, at(o, X), z)) for o in eight(B)))
    print("%-30s best of 8: lower %.2f (orientation %d; 99%% of controls under %.2f), upper %.2f (orientation %d; %.2f)" % (nm, *sum(((r[s][np.abs(r[s]).argmax()], np.abs(r[s]).argmax(), np.nanpercentile(ctl[s], 99)) for s in D), ())), flush=True)
