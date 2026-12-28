"""Test 21 of CHECKS.txt: the whole corner square of BROTHER beside the middle one. nice PY -B analysis/mnat-round13/corner.py WORK > analysis/mnat-round13/corner.txt   (from the project folder; WORK as made by analysis/mnat-round12/brother_data.py)"""
import sys, numpy as np; from scipy.ndimage import maximum_filter, uniform_filter, label, map_coordinates; from PIL import Image
W = sys.argv[1]; Y, X = np.mgrid[:512, :512]; IN = np.abs(Y - 255.5) + np.abs(X - 255.5) <= 146; rng = np.random.default_rng(21); full = {k: np.load(f"{W}/brother_{k}.npy")[:262144].reshape(512, 512, 3) for k in ("WebM", "MP4")}
Q = {k: {"middle": v, "corner": np.roll(v, (256, 256), (0, 1))} for k, v in full.items()}; br = lambda I: I.max(2); NAME = {(0, 1): "across", (1, 0): "down", (1, 1): "slanting to the right", (1, -1): "slanting to the left"}
def runs(g):
    out = []
    for (dy, dx), (py, px) in (((0, 1), (1, 0)), ((1, 0), (0, 1)), ((1, 1), (1, -1)), ((1, -1), (1, 1))):
        ok = IN & (g >= 40) & (g - np.roll(g, (py, px), (0, 1)) >= 30) & (g - np.roll(g, (-py, -px), (0, 1)) >= 30); st = ok & ~np.roll(ok, (dy, dx), (0, 1))
        for y, x in zip(*np.where(st)):
            l = []
            while ok[y, x]: l.append((y, x)); y += dy; x += dx
            if len(l) >= 10: out.append(((dy, dx), l))
    return out
def lacking(L, o): m = maximum_filter(o, 3); return [r for r in L if np.mean([m[p] <= 10 for p in r[1]]) >= .7]
def both(s): a, b = runs(br(Q["WebM"][s])), runs(br(Q["MP4"][s])); c = {(d, p) for d, l in b for p in l}; return [r for r in a if np.mean([(r[0], p) in c for p in r[1]]) > .5]
def areas(g, o): a, b = uniform_filter((g > 40) * 1., 9), uniform_filter((o > 40) * 1., 9); core = np.abs(Y - 255.5) + np.abs(X - 255.5) <= 138; q, n = label(core & (a >= .4) & (b <= .1)); z = np.bincount(q.ravel())[1:]; return q, [i + 1 for i in np.flatnonzero(z >= 40)], z
found = {}
for s, t in (("corner", "middle"), ("middle", "corner")):
    L = both(s); g, o = br(Q["WebM"][s]), br(Q["WebM"][t]); O = lacking(lacking(L, o), br(Q["MP4"][t])); q, a, z = areas(g, o); found[s] = O, np.isin(q, a); mv = []
    for _ in range(30): v = tuple(int(e) for e in rng.integers(20, 101, 2) * rng.choice([-1, 1], 2)); mv.append(v)
    far = [(len(lacking(L, np.roll(o, v, (0, 1)))), len(areas(g, np.roll(o, v, (0, 1)))[1])) for v in mv]; print(f"lines in the {s} square: {len(L)}; lacking in the {t}: {len(O)}, together {sum(len(r[1]) for r in O)} pixels; areas lacking: {len(a)}, together {int(z[[i - 1 for i in a]].sum()) if a else 0} pixels; lit pixels: {(g[IN] > 40).mean():.3f}; with the other square slid: lines {np.median([f[0] for f in far]):.0f} ({min(f[0] for f in far)} to {max(f[0] for f in far)}), areas {np.median([f[1] for f in far]):.0f}")
    for d, l in sorted(O, key=lambda r: -len(r[1])): print(f"    line {NAME[d]}: rows {l[0][0]} to {l[-1][0]}, columns {l[0][1]} to {l[-1][1]}, {len(l)} pixels, brightness {np.median([g[p] for p in l]):.0f}")
    for i in a: r, c = np.where(q == i); print(f"    area: rows {r.min()} to {r.max()}, columns {c.min()} to {c.max()}, {len(r)} pixels")
    print("    share of a line's pixels, by direction:", {NAME[d]: sum(len(l) for e, l in L if e == d) for d in NAME})
g = np.arange(-104, 104, .5) + .25; V, U = np.meshgrid(g, g, indexing="ij"); C, S = np.cos(np.pi / 4), np.sin(np.pi / 4); r, c = 255.5 + V * C - U * S, 255.5 + V * S + U * C    # level square, two steps a pixel, nearest pixel only
np.savez_compressed(f"{W}/corner_found.npz", **{s + "_lines": np.array([p for _, l in found[s][0] for p in l]).reshape(-1, 2) for s in found}, **{s + "_areas": found[s][1] for s in found})
near = lambda I: I[np.round(r).astype(int), np.round(c).astype(int)]
from PIL import ImageDraw, ImageFont
F = ImageFont.truetype("DejaVuSans.ttf", 20); cut = slice(108, 404); hide = lambda I: np.where(IN[..., None], I, 34)
def sheet(tiles, names, f):
    h, w = tiles[0].shape[:2]; im = Image.new("RGB", (w * len(tiles) + 16 * (len(tiles) + 1), h + 56), (252, 252, 251)); d = ImageDraw.Draw(im)
    for i, (t, n) in enumerate(zip(tiles, names)): im.paste(Image.fromarray(np.clip(t, 0, 255).astype(np.uint8)), (16 + i * (w + 16), 44)); d.text((16 + i * (w + 16), 10), n, fill=(30, 30, 30), font=F)
    im.save(f, optimize=True)
big = lambda I, k: np.repeat(np.repeat(I, k, 0), k, 1); M = {s: Q["WebM"][s] for s in ("corner", "middle")}
sheet([big(hide(M[s])[cut, cut], 3) for s in M], ["The corners, put together", "The middle"], "analysis/mnat-round13/corner-as-posted.png")
sheet([big(near(M[s]), 2) for s in M], ["The corners, turned until level", "The middle, turned until level"], "analysis/mnat-round13/corner-level.png")
def diff(s, t): a, b = br(M[s]), maximum_filter(br(M[t]), 3); I = np.repeat((a * .3)[..., None], 3, 2); k = (a >= 40) & (b <= 10); I[k] = np.array([42, 120, 214]) * 1.0; return I
sheet([big(near(diff("corner", "middle")), 2), big(near(diff("middle", "corner")), 2)], ["Blue: only in the corners", "Blue: only in the middle"], "analysis/mnat-round13/corner-lacking.png")
