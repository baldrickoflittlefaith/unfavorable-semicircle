"""python check.py N : is a real satellite picture of a known place found by the search? See CHECKS.txt."""
import sys; n = int(sys.argv[1]); sys.argv = ["x", "18", "250", "0", "1", "/dev/null"]
import search as s; from s2 import *
Z = np.fromfile(WORK + "/coarse.bin", np.uint8).reshape(5000, -1)      # cells that touch the sea are left out: it is empty in the water map
def inland(a, b): i, j = int((60 - a) / .002), int((120 + b) / .002); return (Z[max(0, i - 400):i + 400, max(0, j - 700):j + 700] <= 100).all()
cell = [c for c in (l.split("\t") for l in open(HERE + "/cells.tsv").read().split("\n") if "\tcontrol\t" in l) if inland(float(c[2]), float(c[3]))][n * 9]; g = np.random.default_rng(100 + n)
la, lo = float(cell[2]), float(cell[3]); sc, a = float(np.exp(g.uniform(np.log(28), np.log(90)))), float(g.uniform(0, 360))
k = 1 / np.cos(np.radians(la)); w = water(*merc(la, lo), 60e3 * k, 100 * k, "k%d" % n)
while True:                                   # a place with 5 to 50% of water, not open sea
    dx, dy = g.uniform(-25e3, 25e3, 2); i, j, h = int(600 + dy / 100), int(600 + dx / 100), int(150 * sc / 100)
    if .05 < w[i - h:i + h, j - h:j + h].mean() < .5: break
im, r = view(la, lo, 25e3 + 360 * sc, 11 if sc < 45 else 10); y, x = [v.ravel() for v in np.mgrid[0:s.H, 0:s.W]]; ex, ey = s.place(x - s.cx0, y - s.cy0, a, 0); mid = (len(im) - 1) / 2; blur = max(.01, .5 * sc / r)
p = np.stack([N.map_coordinates(N.gaussian_filter(im[..., c].astype(float), blur), [mid + (dy + ey * sc) / r, mid + (dx + ex * sc) / r], order=1).reshape(s.H, s.W) for c in range(3)], 2).astype(np.float32)
s.A = dict(white=p[..., 2] / 255, black=(p.max(2) < np.median(p.max(2))).astype(np.float32)); Image.fromarray(np.clip(p * 2, 0, 255).astype(np.uint8)).save(WORK + "/check%d.png" % n); s.cx, s.cy, s.C = s.fields(10, s.D); s.fx, s.fy, s.Fi = s.fields(5, 4)
b = max(s.run(cell[0], la, lo), key=lambda t: t[5]); d = np.hypot(b[9] - dx, b[10] - dy) / sc
print("%s true: %.1f m per pixel, turn %.1f | found %.1f, %.1f, mirrored %d, centre %.1f pixels off, map %s fitted on %s | S %.3f" % (cell[0], sc, a, b[6], b[7], b[8], d, b[1], b[2], b[5]))
