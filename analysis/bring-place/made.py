"""Made pictures: terrain of another year (Sentinel-2 cloudless 2016) under BRING's own noise and patterns. python made.py filters | limits   (STEP 1 of CHECKS.txt)"""
from search import *
z = lambda v: (v - v.mean()) / (v.std() + 1e-9)
def moved(seed):
    "BRING's own grey, its holes filled from their neighbours, turned, mirrored and moved round by at least a quarter of its size"
    g = np.random.default_rng(seed); a, m = bring(); w = N.convolve(a * m, np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])); k = N.convolve(m * 1., np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])); pick = np.where(m, a, 0)
    sh = np.roll(np.where(m, a, 0), 1, 1); f = np.where(m, a, sh)             # a hole takes one real neighbour, so that the noise keeps its strength
    f = np.rot90(f, g.integers(4)); f = f[:, ::-1] if g.integers(2) else f; return np.roll(f, g.integers(37, 111, 2), (0, 1))
def cut(layer, x, y, s, a, m, size=147, colour=False):
    "terrain at the picture's size: middle at Mercator x, y; s ground metres a pixel; turned by a, mirrored if m"
    zoom = min(14, int(np.ceil(np.log2(RES(0) / (s * K))))); r = RES(zoom); h = size * .75 * s; la, lo = unmerc(x, y); im, x0, y0 = square(layer, zoom, la, lo, h * 1.02 * K * np.cos(np.radians(la))); im = im.astype(np.float32).mean(2)
    if s * K / r > 1.2: im = N.gaussian_filter(im, .4 * s * K / r)
    yy, xx = np.mgrid[:size, :size] - (size - 1) / 2; u = -xx if m else xx; c, d = np.cos(np.radians(a)), np.sin(np.radians(a)); E_, S_ = c * u - d * yy, d * u + c * yy
    return N.map_coordinates(im, [(y0 - y + S_ * s * K) / r - .5, (x - x0 + E_ * s * K) / r - .5], order=1)
def place(seed, s):
    g = np.random.default_rng(1000 + seed); h = 140e3 * K; return AX + g.uniform(-h, h), AY + g.uniform(-h, h), s * g.uniform(.98, 1.02), g.uniform(0, 360), int(g.integers(2))
def mix(t, n, v, kind):
    if kind == "sum": return np.sqrt(v) * z(t) + np.sqrt(1 - v) * z(n)
    return np.abs(np.clip(127 + 127 * np.sqrt(v) * z(t), 0, 255) - n)                 # difference of two pictures of 0 to 255
MASK = bring()[1]
def asked(pic, mp, p, i, dt=3., ds=1.04):
    "the likeness at the true place when only turns and scales on the search's own grid are tried (the scale's place in the grid drawn at random)"
    x, y, s, a, m = p; e = np.random.default_rng(500 + i).uniform(); k = a // dt * dt; return near(pic, mp, x, y, s, 0, m, turns=(k, k + dt), sizes=(ds ** -e, ds ** (1 - e)))[0]
if __name__ == "__main__":
    LAY = "s2cloudless_3857"; maps = dict(light=light_map(), water=water_map())
    if sys.argv[1] == "filters":
        for s in (16., 64.):
            T = [(place(i, s), cut(LAY, *place(i, s))) for i in range(12)]; h = 50e3 * K if s < 30 else AH
            for lo, hi in ((1.5, 6), (1.5, 12), (1.5, 25), (2, 12), (2, 25), (3, 12), (3, 25), (4, 25)):
                for nm, mp in maps.items():
                    q = Picture(moved(1), MASK, lo, hi); th = search(q, mp, AX, AY, h, [s]); th = th[th[:, 0] == 0][:, 6].max(); o = []
                    for v in (.05, .1, .2): L = [near(Picture(mix(t, moved(i), v, "sum"), MASK, lo, hi), mp, *p)[0] for i, (p, t) in enumerate(T)]; o.append("v %.2f: middle %.3f, over %2d of 12" % (v, np.median(L), np.sum(np.array(L) > th)))
                    print("%3.0f m, LO %.1f HI %2d, %s: threshold %.3f | %s" % (s, lo, hi, nm, th, " | ".join(o)), flush=True)
    if sys.argv[1] == "limits":
        lo, hi = float(sys.argv[2]), float(sys.argv[3])
        for s in (16., 64., 8., 225., 32., 128.):
            T = [(place(i, s), cut(LAY, *place(i, s))) for i in range(10)]
            for nm, mp in maps.items():
                th = max((lambda r: r[r[:, 0] == 0][:, 6].max())(search(Picture(moved(j), MASK, lo, hi), mp, AX, AY, AH, [s])) for j in ((1, 2) if s > 12 else (1,)))
                for kind in ("sum", "difference"):
                    o = [int(sum(asked(Picture(mix(t, moved(i), v, kind), MASK, lo, hi), mp, p, i) > th for i, (p, t) in enumerate(T))) for v in (.02, .05, .1, .15, .2, .35, .5)]
                    print("%3.0f m, %s, %s: threshold %.3f; found of 10 at v = 0.02 0.05 0.1 0.15 0.2 0.35 0.5: %s" % (s, nm, kind, th, " ".join(map(str, o))), flush=True)
