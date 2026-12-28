"""python land.py : is the pattern on dry land the same too, with all water taken out? See CHECKS.txt."""
import refine as r; from s2 import *; s = r.s; M = 160
p = np.loadtxt(HERE + "/best.txt"); lat, lon = unmerc(r.X + p[4] * r.k, r.Y - p[5] * r.k); H, W = 296, 631
yy, xx = [v.ravel().astype(float) for v in np.mgrid[-M:H + M, -M:W + M]]; e, n = r.ground(p, xx, yy); shp = (H + 2 * M, W + 2 * M)
raw = WORK + "/ever.bin"; half = 14e3 * r.k; cx, cy = r.X + p[4] * r.k, r.Y - p[5] * r.k; q = 2801
subprocess.run(["gdalwarp", "-q", "-overwrite", "-t_srs", "EPSG:3857", "-te", *map(str, (cx - half, cy - half, cx + half, cy + half)), "-ts", str(q), str(q), "-r", "near", "-srcnodata", "None", "-of", "ENVI", WORK + "/water.vrt", raw], check=True)
ever = np.fromfile(raw, np.uint8).reshape(q, q); ever = (ever >= 1) & (ever <= 100); far = N.distance_transform_edt(~ever) * 10. > 91; i = np.rint((q - 1) / 2 + (n - p[5]) / 10).astype(int), np.rint((q - 1) / 2 + (e - p[4]) / 10).astype(int); land = far[i].reshape(shp)
im, _ = view(lat, lon, 14e3, 13); mp = 2 * np.pi * R / 256 / 2 ** 13; mid = (len(im) - 1) / 2; lum = N.map_coordinates(im.astype(float).mean(2), [mid + (n - p[5]) * r.k / mp, mid + (e - p[4]) * r.k / mp], order=1).reshape(shp)
def dog(a, m):
    f = lambda g: N.gaussian_filter(a * m, g) / np.maximum(N.gaussian_filter(m.astype(float), g), 1e-3); return f(2) - f(12)
A = s.panel(); keep = N.uniform_filter((A["white"] > .5).astype(float), 11) < .3; S = dog(lum, land)
def like(dy, dx, box=None):
    l = land[M + dy:M + dy + H, M + dx:M + dx + W]; m = land[M:M + H, M:M + W] & l & keep; b = S[M + dy:M + dy + H, M + dx:M + dx + W]
    if box is not None: m = m & box
    return np.corrcoef(P[m], b[m])[0, 1], int(m.sum())
P = dog(A["black"], keep & land[M:M + H, M:M + W]); g = np.random.default_rng(5); sh = []
while len(sh) < 400:
    d = g.integers(-150, 151, 2)
    if 40 <= np.hypot(*d) <= 150: sh.append(d)
col = np.arange(W)[None] * np.ones((H, 1))
for name, box in (("whole panel", None), ("left half", col < 315), ("right half", col >= 316)):
    z, c = like(0, 0, box); w = np.array([like(*d, box)[0] for d in sh]); near = max((like(a, b, box)[0], a, b) for a in range(-20, 21) for b in range(-20, 21))
    print("%s: likeness %.3f over %d land pixels; 400 wrong shifts: mean %.3f, standard deviation %.3f, highest %.3f; best near shift %.3f at %d down, %d right" % (name, z, c, w.mean(), w.std(), w.max(), *near))
print("sideways shift:", ", ".join("%d %.2f" % (d, like(0, d)[0]) for d in range(-100, 101, 20)))
g0 = lambda c, rw: unmerc(*[v for v in (lambda E: (r.X + E[0] * r.k, r.Y - E[1] * r.k))(r.ground(p, c - 1., rw - 331.))])
print("column 316, row 477: %.4f N %.4f W. Column 350.5, row 477: %.4f N %.4f W (mnat: 54.1340 N 73.1199 W)" % (g0(316., 477.)[0], -g0(316., 477.)[1], g0(350.5, 477.)[0], -g0(350.5, 477.)[1]))
lac = np.cos(np.radians(lat)) * r.k; print("ground per pixel %.2f m wide, %.2f m high; in the 750-column picture %.2f m wide (mnat: about 14.7)" % (p[0] * lac, p[1] * lac, p[0] * lac * 14 / 15))
