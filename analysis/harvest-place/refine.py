"""python refine.py : the fit found at La Grande 4 (map BLACK, 15.4 m per pixel, north up) refined; width and height of a pixel, turn and slant free. Each half alone, then both. Pictures: place.png."""
import sys; sys.argv = ["x", "9", "18", "0", "1", "/dev/null"]
import search as s
from lib import *
LA, LO_ = 53.9, -73.3; k = 1 / np.cos(np.radians(LA)); X, Y = merc(LA, LO_); START = (15.4244, 15.4244, -.1, 0., 11217.4 + 8 * 15.42, -26065.3)
res = 10.; half = 45e3; w = water(X, Y, half * k, res * k, "ref"); mid = (len(w) - 1) / 2
F = {}
for sig in (5, 3): f = s.field(N.gaussian_filter(w.astype(np.float32), sig * 15.4 / res)); F[sig] = f.real.copy(), f.imag.copy()
y, x = [v.ravel() for v in np.mgrid[1.5:s.H:3, 1.5:s.W:3]]
B = {}
for sig in (5, 3):
    for q in s.A: f = s.field(N.gaussian_filter(s.A[q], sig)); B[q, sig] = N.map_coordinates(f.real, [y, x], order=1) + 1j * N.map_coordinates(f.imag, [y, x], order=1)
def ground(p, x, y):
    sx, sy, a, sl, dx, dy = p; c, d = np.cos(np.radians(a)), np.sin(np.radians(a)); u, v = (x - s.cx0) * sx + (y - s.cy0) * sy * np.tan(np.radians(sl)), (y - s.cy0) * sy; return dx + c * u - d * v, dy + d * u + c * v
def like(p, q, sig, u):
    e, n = ground(p, x[u], y[u]); P = [mid + n / res, mid + e / res]; t = N.map_coordinates(F[sig][0], P, order=1) + 1j * N.map_coordinates(F[sig][1], P, order=1); v = B[q, sig][u] * np.exp(2j * np.radians(p[2]))
    return float((np.conj(v) * t).real.sum() / np.sqrt((np.abs(v) ** 2).sum() * (np.abs(t) ** 2).sum()))
def fit(q, sig, u, p):
    p = list(p); st = [.4, .4, 1., 1., 80., 80.]; now = like(p, q, sig, u)
    for _ in range(9):
        for _ in range(4):
            for i in range(6):
                for g in (-1, 1):
                    t = list(p); t[i] += g * st[i]; z = like(t, q, sig, u)
                    if z > now: now, p = z, t
        st = [v / 1.7 for v in st]
    return now, p
if __name__ == "__main__":
    L, Rr = x < s.cx0, x >= s.cx0; lat = lambda p: unmerc(X + p[4] * k, Y - p[5] * k); say = lambda p: "pixel %.3f m wide, %.3f m high, turn %.2f, slant %.2f, centre %.4f N %.4f W" % (p[0], p[1], p[2], p[3], lat(p)[0], -lat(p)[1])
    for sig in (5, 3):
        for q in ("black", "white"):
            for n, u, o in (("left", L, Rr), ("right", Rr, L), ("both", L | Rr, None)):
                z, p = fit(q, sig, u, START); print("smoothing %d, map %s, fitted on %s: %.3f%s | %s" % (sig, q, n, z, "" if o is None else "; other half %.3f" % like(p, q, sig, o), say(p)))
                if (sig, q, n) == (3, "black", "both"): best = p
    np.savetxt(HERE + "/best.txt", best); lac = np.cos(np.radians(lat(best)[0])); g = best[0] * k * lac, best[1] * k * lac   # true ground size at that latitude
    print("Web Mercator size of a pixel %.3f x %.3f m; as a zoom level %.3f and %.3f; ground at the place %.3f x %.3f m" % (best[0] * k, best[1] * k, *[np.log2(2 * np.pi * R / 256 / (v * k)) for v in best[:2]], *g))
