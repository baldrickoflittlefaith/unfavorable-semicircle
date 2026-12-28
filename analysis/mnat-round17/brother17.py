"""Test 4 of CHECKS.txt: round 16's test 6, with controls made of BROTHER's own lines.   PY -B brother17.py > brother17.txt"""
import os; import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter, sobel
A = np.asarray(Image.open("../brother-texture/brother-exact.png").convert("RGB"))[::2, ::2].astype(float); assert A.shape == (512, 512, 3); rg = np.random.default_rng(17); r, c = np.mgrid[:512, :512]; cc, rr = (c + 256) % 512 - 256., (r + 256) % 512 - 256.; paste = abs(cc) + abs(rr) <= 151; lit = A.max(2) > 60; share = lit.mean()
def border(L):
    o = []
    for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        u = s1 * cc + s2 * rr; v = s1 * cc - s2 * rr; on = abs(v) < 145; f = lambda k: max(L[(np.abs(u - k - e) < .6) & on].mean() for e in (-1, 0, 1)); w = [f(k) for k in range(91, 212) if abs(k - 151) >= 4]; o.append((f(151), np.percentile(w, 95)))
    return sum(a > b for a, b in o)
real = border(lit); print("BROTHER: sides above the 95%% line %d of 4; lit share %.3f" % (real, share))
F = {"Sobel": lambda z: np.hypot(sobel(z, 0, mode="wrap"), sobel(z, 1, mode="wrap")), "Find Edges": lambda z: np.abs(z - np.roll(z, 1, 0)) + np.abs(z - np.roll(z, 1, 1))}
def cut(z): z = z + rg.random(z.shape) * 1e-6; return z > np.quantile(z, 1 - share)
def areas():
    q = lit.astype(float); q = np.rot90(q, rg.integers(4)); q = q[:, ::-1] if rg.random() < .5 else q; q = np.roll(q, rg.integers(0, 512, 2), (0, 1)); g = gaussian_filter(q, rg.uniform(1.5, 4), mode="wrap"); lv = np.quantile(g, [.35, .55, .75]); return np.select([g > lv[2], g > lv[1], g > lv[0]], [255., 170., 85.], 0.) + rg.normal(0, 3, g.shape)
for n, e in F.items():
    aft, bef = [], []
    for _ in range(40):
        p = areas(); q = np.roll(p, (256, 256), (0, 1)); aft.append(border(cut(e(np.where(paste, q, p))))); bef.append(border(cut(np.where(paste, e(q), e(p)))))
    aft, bef = np.array(aft), np.array(bef); print(f"{n}: pasted, then outlined: 3 or 4 sides in {(aft >= 3).sum()} of 40, more sides than BROTHER in {(aft > real).sum()}, sides 0 to 4: {np.bincount(aft, minlength=5)}; outlined, then pasted: 3 or 4 sides in {(bef >= 3).sum()}, sides 0 to 4: {np.bincount(bef, minlength=5)}", flush=True)
