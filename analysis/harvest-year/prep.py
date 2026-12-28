"""python prep.py OUT : the held scenes on the panel's grid, dry land only. Uses HARVEST for one thing, where the white-specked areas are. No network. See CHECKS.txt.
OUT/base.npz: scene names, dates, high-passed land pictures, masks. Nothing is written into the project."""
import glob, re, sys, urllib.request
import os; H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H0, "..", "harvest-place"))
from s2 import *
def closed(*a, **k): raise RuntimeError("no network in this test")
urllib.request.urlopen = closed
OUT = sys.argv[1]; p = np.loadtxt(HERE + "/best.txt"); k = 1 / np.cos(np.radians(53.9)); X, Y = merc(53.9, -73.3)
H, W, M, MS = 296, 631, 160, 200; HH, WW = H + 2 * M, W + 2 * M
yy, xx = np.mgrid[-M:H + M, -M:W + M].astype(float); u, v = xx - (W - 1) / 2, yy - (H - 1) / 2
c, d = np.cos(np.radians(p[2])), np.sin(np.radians(p[2])); a, b = u * p[0] + v * p[1] * np.tan(np.radians(p[3])), v * p[1]
de, dn = c * a - d * b, d * a + c * b                                            # metres east and south of the panel's middle
P = [MS + (H - 1) / 2 + dn / p[1], MS + (W - 1) / 2 + de / p[0]]                  # the same places in the held cuts
q = 2801; ever = np.fromfile(WORK + "/ever.bin", np.uint8).reshape(q, q); ever = (ever >= 1) & (ever <= 100)
dist = N.distance_transform_edt(~ever) * 10.; dist = dist[np.rint((q - 1) / 2 + dn / 10).astype(int), np.rint((q - 1) / 2 + de / 10).astype(int)]
pan = picture()[330:626, 0:631].astype(float); white = N.uniform_filter((pan[..., 2] > 127).astype(float), 11) > .3
keep = N.distance_transform_edt(~white) >= 16; keep[60:115, 505:580] = False      # the pale slanted line, part 8
def dog(z, m, lo=2., hi=12.):
    f = lambda g: N.gaussian_filter(z * m, g) / np.maximum(N.gaussian_filter(m.astype(float), g), 1e-3); return f(lo) - f(hi)
def main():
    lat, lon = unmerc(X + p[4] * k, Y - p[5] * k); im, _ = view(lat, lon, 14e3, 13); mp = 2 * np.pi * R / 256 / 2 ** 13; mid = (len(im) - 1) / 2
    mos = np.stack([N.map_coordinates(im[..., i].astype(float), [mid + dn * k / mp, mid + de * k / mp], order=1) for i in range(3)])
    land = dist > 91; names, raws, val = [], [], []; core = np.zeros((HH, WW), bool); core[M:M + H, M:M + W] = keep; core &= land
    print("panel land pixels used: %d of %d (%.1f%%); at 182 m from water %d" % (core.sum(), H * W, 100 * core.sum() / H / W, (core & (dist > 182)).sum()))
    ref = dog(mos[0], land); rows = []
    for f in sorted(glob.glob(WORK + "/scenes/*.bin")):
        z = np.fromfile(f, np.float32).reshape(H + 2 * MS, W + 2 * MS); ok = N.map_coordinates((z > 0).astype(float), P, order=1) > .999; n = os.path.basename(f)[:-4]
        day = re.search(r"_(\d{8})", n).group(1); empty = 1 - ok[core].mean()
        if empty > .35: rows.append((n, day, empty, np.nan, np.nan)); continue
        z = N.map_coordinates(z, P, order=1); m = land & ok; s = dog(z, m); t = core & ok; r = np.corrcoef(s[t], ref[t])[0, 1]; rows.append((n, day, empty, r, z[t].mean()))
        if r > .3: names.append(n); raws.append(np.where(ok, z, 0).astype(np.float32)); val.append(r)
    open(OUT + "/scenes.tsv", "w").write("scene\tday\tempty share of the land used\tlikeness to the 2020 mosaic\tmean value\n" + "".join("%s\t%s\t%.3f\t%.3f\t%.0f\n" % r for r in rows))
    np.savez(OUT + "/base.npz", names=np.array(names), raw=np.array(raws), r=np.array(val), core=core, land=land, dist=dist, mos=mos)
    r = np.array([x[3] for x in rows]); print(len(rows), "scenes;", np.isfinite(r).sum(), "with at least 65% of the land; likeness over .3 .5 .6 .7 .8:", [(r > t).sum() for t in (.3, .5, .6, .7, .8)])
if __name__ == "__main__": main()
