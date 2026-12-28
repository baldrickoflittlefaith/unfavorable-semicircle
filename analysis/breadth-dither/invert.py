"""I1 to I3: mean colour differences from the shares of the states.   nice PYTHON -B analysis/breadth-dither/invert.py > analysis/breadth-dither/invert.txt   Writes analysis/breadth-dither/breadth-dither.png"""
import sys; sys.path[:0] = ["analysis/breadth-dither"]; from stats import *; from dither import *; from scipy.ndimage import gaussian_filter as gf, uniform_filter as uf; from PIL import Image, ImageDraw, ImageFont; import matplotlib
rng = np.random.default_rng(6); IN = lambda H, *s: np.isin(H, s) * 1.; h, w = 8, 64
SIG = {"red less green": lambda H: IN(H, 0, 5) - IN(H, 2, 3), "green less blue": lambda H: IN(H, 1, 2) - IN(H, 4, 5), "red on": lambda H: IN(H, 0, 1, 5), "green on": lambda H: IN(H, 1, 2, 3), "blue on": lambda H: IN(H, 3, 4, 5)}
def win(v, ok): a = (v * ok)[:, :1024].reshape(128 // h, h, 1024 // w, w).sum((1, 3)); b = ok.reshape(128 // h, h, 1024 // w, w).sum((1, 3)); return np.where(b > 40, a / np.maximum(b, 1), np.nan)
def cor(a, b): o = np.isfinite(a) & np.isfinite(b); return round(float(np.corrcoef(a[o], b[o])[0, 1]), 3)
strip = (np.arange(1024) // 8 % 2 == 0)[None]
def halves(H, f): ok = H >= 0; return cor(win(f(H), ok & strip), win(f(H), ok & ~strip))
def enlarge(S):
    """through the enlargement and back, as BREADTH was read: 1,024 to 1,370 to 1,376 columns, 128 to 214 rows, one copy of each pixel kept"""
    x = np.arange(1376); sx = ((2 * ((2 * x + 1) * 1370 // 2752) + 1) * 1024) // 2740; sy = (2 * np.arange(1, 214) + 1) * 128 // 428; L = S[sy][:, sx]; o = np.full(S.shape, -1); o[np.repeat(sy, 1376), np.tile(sx, 213)] = L.ravel(); return o
print("I1 known pictures by us, windows of", h, "x", w)
for m in range(3):
    a = np.stack([gf(rng.normal(size=(128, 1024)), (12, 50)) for _ in range(3)], 2); a = np.clip(np.array([.2, .47, .52]) + .12 * a / a.std(), 0, 1); one = np.ones((128, 1024), bool)
    for k in ("Floyd-Steinberg", "three below, equal"):
        H = spoil(enlarge(states(steps(a, k))), rng)
        for nm, (p, q) in (("red less green", (0, 1)), ("green less blue", (1, 2))):
            t = win(a[..., p] - a[..., q], one); r = win(SIG[nm](H), H >= 0); print(f"  picture {m + 1}, {k}, {nm}: correlation with the truth {cor(r, t)}, typical error {np.nanstd(r - t):.3f}, spread of the truth {t.std():.3f}, halves {halves(H, SIG[nm])}")
    if m == 0: known = (a, H)
X = np.full(H0.shape, -1); X[H0 >= 0] = rng.permutation(H0[H0 >= 0]); print("I2 halves of the window against each other: BREADTH, pixels shuffled")
for nm, f in SIG.items(): v = win(f(H0), H0 >= 0); print(f"  {nm}: {halves(H0, f)}, {halves(X, f)}; map from {np.nanmin(v):.2f} to {np.nanmax(v):.2f}, spread {np.nanstd(v):.3f} (shuffled {np.nanstd(win(f(X), X >= 0)):.3f})")
print("I3 spread of the share of green, windows 8 x 16")
for nm, H in (("BREADTH", H0), ("known picture, three below", known[1])):
    s, n = share(IN(H, 0, 1, 5) > 0, H >= 0); u, _ = share(H == 6, H >= 0)
    for zn, z in (("no red", (s < .5) & (n > 24.5)), ("no unchanged", (u < .5) & (n > 24.5)), ("everywhere", H >= 0)):
        ok = z & (H >= 0); v = (IN(H, 1, 2, 3) * ok).reshape(16, 8, 64, 16).sum((1, 3)); c = ok.reshape(16, 8, 64, 16).sum((1, 3)); k = c > 76
        if k.sum() > 9: q = v[k] / c[k]; print(f"  {nm}, {zn}: {k.sum()} windows, mean {q.mean():.3f}, spread {q.std():.3f}, chance {np.sqrt((q.mean() * (1 - q.mean()) / c[k]).mean()):.3f}")
def pic(H, f): ok = (H >= 0) * 1.; g = lambda v: gf(v, (1.5, 6)); return g(f(H) * ok) / np.maximum(g(ok), .05)
def shade(v, lim=.7): t = np.clip(v / lim, -1, 1)[..., None]; return np.where(t < 0, 128 + t * (128 - np.array([20, 70, 60])), 128 + t * (np.array([250, 170, 90]) - 128)).astype(np.uint8)
F = ImageFont.truetype(matplotlib.get_data_path() + "/fonts/ttf/DejaVuSans.ttf", 18); im = Image.new("RGB", (1576, 5 * 306 + 14), (12, 12, 12)); d = ImageDraw.Draw(im); rg, gb = SIG["red less green"], SIG["green less blue"]
for i, (t, v) in enumerate((("BREADTH: share of (red, magenta) less share of (green, cyan), smoothed. Gray: equal; orange: more red; dark: more green", pic(H0, rg)), ("BREADTH: share of (green, yellow) less share of (blue, magenta). Orange: more green; dark: more blue", pic(H0, gb)), ("Control: the first map, BREADTH's pixels in random order", pic(X, rg)), ("Picture made by this project: its true red less green", known[0][..., 0] - known[0][..., 1]), ("The same picture after dithering and loss of pixels, calculated like the first map", pic(known[1], rg)))): d.text((20, 10 + i * 306), t, font=F, fill=(205, 205, 205)); im.paste(Image.fromarray(shade(v)).resize((1536, 256), 0), (20, 38 + i * 306))
im.save("analysis/breadth-dither/breadth-dither.png", optimize=True)
