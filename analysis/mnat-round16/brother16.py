"""Tests 5 and 6 of CHECKS.txt, on BROTHER in its exact layout, every second pixel (512 x 512).   usage: PY -B brother16.py > brother16.txt"""
import glob, os; os.environ["OMP_NUM_THREADS"] = "1"; import numpy as np; from PIL import Image; from scipy.ndimage import uniform_filter, sobel, gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)); A = np.asarray(Image.open(H + "/../brother-texture/brother-exact.png").convert("RGB"))[::2, ::2].astype(float); assert A.shape == (512, 512, 3); rg = np.random.default_rng(5)
r, c = np.mgrid[:512, :512]; X, Y = (c - 255.5 + r - 255.5) / 2**.5, (c - 255.5 - (r - 255.5)) / 2**.5
# the copied square stands on its corner round the picture's own corner (cyclic): rows + columns from there up to 150 (../mnat-repo/pictures, page BROTHER)
cc, rr = (c + 256) % 512 - 256 + .0, (r + 256) % 512 - 256 + .0; paste = abs(cc) + abs(rr) <= 151
print("5 THE DRAWING'S COLOUR"); lit = A.max(2) > 60; ch = A.max(2) - A.min(2); d = uniform_filter(lit.astype(float), 15, mode="wrap"); bins = [0, .05, .1, .15, .2, .3, .5]
def five(ch, thr, drawing, rest, show=True):
    q = []; t = []
    for a, b in zip(bins, bins[1:]):
        m = lit & (d >= a) & (d < b); n1, n2 = (m & drawing).sum(), (m & rest).sum(); s1, s2 = ((ch > thr)[m & z].mean() if (m & z).sum() >= 50 else np.nan for z in (drawing, rest)); q.append(s1 / s2 if s2 else np.nan); t.append(f"{a:.2f}-{b:.2f}: {s1:.3f} ({n1}) and {s2:.3f} ({n2})")
    ok = sum(v >= .8 for v in q)
    if show: print("  ", "; ".join(t), "| at least 0.8 of the rest in", ok, "of", sum(np.isfinite(q)))
    return ok, sum(np.isfinite(q))
for axis, U, V in (("across = down-right diagonal", X, Y), ("across = up-right diagonal", Y, X)):
    dr = (U >= 50) & (U <= 175) & (abs(V) <= 130); dr = dr & ~paste; rest = ~dr & ~paste
    for thr in (20, 40, 60): print(f"  {axis}, coloured = more than {thr}: drawing and rest by density"); five(ch, thr, dr, rest)
    fail = 0
    for _ in range(20): z = ch.copy(); z[dr & (rg.random(z.shape) < .9)] = 0; o = five(z, 20, dr, rest, False); fail += o[0] < o[1] - 1
    print(f"  control, 90% of the drawing's pixels made grey: noticed in {fail} of 20")
print("6 THE BORDER OF THE COPIED CORNERS")
def border(L):                                                              # lit share on each of the four border lines of the copied square, against parallels
    o = []
    for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        u = s1 * cc + s2 * rr; v = s1 * cc - s2 * rr; on = abs(v) < 145; f = lambda k: max(L[(np.abs(u - k - e) < .6) & on].mean() for e in (-1, 0, 1)); w = [f(k) for k in range(151 - 60, 151 + 61) if abs(k - 151) >= 4]; o.append((f(151), float(np.percentile(w, 95)), float(np.median(w))))
    return o
R = border(lit); print("  four sides: lit share on the line, 95% of parallel lines, their middle:", *[tuple(round(v, 3) for v in t) for t in R]); print("  sides above the 95% line:", sum(a > b for a, b, _ in R), "of 4")
S = [f for f in np.load(H + "/../shared-sources/set.npz", allow_pickle=True).items() if f[1].ndim == 3 and min(f[1].shape[:2]) >= 100]; hit = 0; n = 0; old = 0
for j in range(40):
    p = S[j % len(S)][1][..., :3].astype(float).mean(2); a, b = (rg.integers(0, s - 99) for s in p.shape); p = np.asarray(Image.fromarray(p[a:a + 100, b:b + 100].astype(np.uint8)).resize((512, 512), Image.BICUBIC), float); p = gaussian_filter(p, 2)
    q = np.roll(p, (256, 256), (0, 1)); e = lambda z: np.hypot(sobel(z, 0, mode="wrap"), sobel(z, 1, mode="wrap"))
    z = e(np.where(paste, q, p)); w = np.where(paste, e(q), e(p))
    for k, z in ((0, z), (1, w)):
        l = z > np.percentile(z, 100 * (1 - lit.mean())); v = sum(x > y for x, y, _ in border(l)) >= 3; hit += v * (k == 0); old += v * (k == 1)
print(f"  control: pasted, then outlined: noticed on 3 or 4 sides in {hit} of 40; outlined, then pasted: {old} of 40")
