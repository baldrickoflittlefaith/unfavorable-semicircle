"""Second round with new pictures, blur, coarse colour and small sources.  python3 -B analysis/brill-small/codecs2.py"""
import sys; sys.path.insert(0, "analysis/brill-small")
import importlib.util as u
s = u.spec_from_file_location("c1", "analysis/brill-small/codecs.py"); c1 = u.module_from_spec(s); s.loader.exec_module(c1)
from model import *; from scipy.ndimage import gaussian_filter
c1.rng = rng = np.random.default_rng(77); H, W = 905, 907; pil, ff, x4 = c1.pil, c1.ff, c1.x4
def picture(smooth): x = c1.picture(); return np.asarray(gaussian_filter(x.astype(float), (1.5, 1.5, 0)).clip(0, 255)).astype(np.uint8) if smooth else x
def finish(x, m, blur, size=(1000, 1000)):
    x = np.asarray(Image.fromarray(x).resize(size, METHODS[m]));
    if blur: x = np.rint(gaussian_filter(x.astype(float), (blur, blur, 0))).astype(np.uint8)
    y = np.asarray(Image.fromarray(x).convert("YCbCr")).astype(float); q = np.quantile(y[..., 0], np.linspace(0, 1, 21)[1:-1]); g = np.linspace(5, 250, 20)[np.digitize(y[..., 0], q)].astype(np.uint8)
    c = np.dstack([np.digitize(y[..., i], np.quantile(y[..., i], (1 / 3, 2 / 3))) for i in (1, 2)]); return pil(np.dstack([g] * 3), "JPEG", quality=85)[..., 0].astype(float), c
def judge(g, c):
    dc = lambda ax: (np.abs(np.diff(c, axis=ax)).sum(2) > 0).mean(0 if ax else 1); r = c1.measure(profile(g), dc(1), 907, 1), c1.measure(profile(g.T), dc(0), 905, 1)
    st = lambda r: r[3] and r[0][2] <= .25 * r[0][4] and r[1][4] <= .25 * r[1][16]; return r, r[0][3] and r[1][3], st(r[0]) and st(r[1])
vp8 = lambda x, q: ff(x, "libvpx", ["-crf", str(q), "-b:v", "50M", "-qmin", str(q), "-qmax", str(q)], "ivf")
def small(x, w, h): return np.asarray(Image.fromarray(x).resize((w, h), Image.BOX))
def s1(x, q): a = small(x, 227, 226); y = np.asarray(Image.fromarray(a).convert("YCbCr")).copy(); f = y[::4, ::4, 1:].repeat(4, 0).repeat(4, 1)[:226, :227]; y[..., 1:] = f; return np.asarray(Image.fromarray(y, "YCbCr").convert("RGB"))
JOBS = [("VP8 video", vp8, (20, 26, 32, 36, 40, 44, 48, 52, 58, 63)), ("JPEG 4:2:0", lambda x, q: pil(x, "JPEG", quality=q, subsampling=2), (4, 10, 20)), ("H.264 4x4, filter", x4("8x8dct=0"), (30, 36, 42)), ("WebP", lambda x, q: pil(x, "WEBP", quality=q), (1, 10, 30)),
 ("S1 227 x 226", s1, (0,)), ("S2 227, four times, then 1000", lambda x, q: np.asarray(Image.fromarray(s1(x, 0)).resize((907, 905), Image.BICUBIC)), (0,)), ("S3 453 JPEG 4:4:4", lambda x, q: pil(small(x, 453, 452), "JPEG", quality=q, subsampling=0), (6, 15, 30)), ("S4 453 JPEG 4:2:0", lambda x, q: pil(small(x, 453, 452), "JPEG", quality=q, subsampling=2), (6, 15, 30))]
X = [picture(i % 2) for i in range(8)]
import warnings; warnings.filterwarnings("ignore")
for name, enc, qs in JOBS:
    for q in qs:
        Y = [enc(x, q) for x in X]
        for blur in (0, .7, 1):
            R = [judge(*finish(y, m, blur)) for y in Y for m in ("bilinear", "bicubic")]; med = lambda i, j, k: np.median([r[0][i][j][k] for r in R])
            print("%-30s q %2d blur %.1f  pattern %2d, strict %2d of 16 | steps 2:%4.1f 4:%4.1f 8:%4.1f 16:%4.1f colour 4:%4.1f 8:%4.1f 16:%4.1f middle %3.0f" % (name, q, blur, sum(r[1] for r in R), sum(r[2] for r in R), *(med(0, 0, k) for k in (2, 4, 8, 16)), *(med(0, 1, k) for k in (4, 8, 16)), np.median([r[0][0][2] for r in R])), flush=True)
