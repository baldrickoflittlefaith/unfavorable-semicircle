"""Which way of storing a picture gives BRILL's two rhythms?  python3 -B analysis/brill-small/codecs.py"""
import io, subprocess, sys, numpy as np; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import posted, luma; from scipy.ndimage import gaussian_filter
rng = np.random.default_rng(5); H, W = 905, 907
def ff(x, codec, opts, fmt):
    h0, w0 = x.shape[:2]; x = np.pad(x, ((0, h0 % 2), (0, w0 % 2), (0, 0)), "edge"); h, w = x.shape[:2]; r = subprocess.run(["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", "-frames:v", "1", "-c:v", codec, "-threads", "1", *opts, "-pix_fmt", "yuv420p", "-f", fmt, "-"], input=x.tobytes(), stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], input=r, stdout=subprocess.PIPE, check=True).stdout, np.uint8).reshape(h, w, 3)[:h0, :w0]
def pil(x, f, **k): b = io.BytesIO(); Image.fromarray(x).save(b, f, **k); return np.asarray(Image.open(b).convert("RGB"))
x4 = lambda p: lambda x, q: ff(x, "libx264", ["-crf", str(q), "-x264-params", p], "h264")
CODECS = {"JPEG 4:2:0": (lambda x, q: pil(x, "JPEG", quality=q, subsampling=2), (6, 12, 25)), "JPEG 4:4:4": (lambda x, q: pil(x, "JPEG", quality=q, subsampling=0), (6, 12, 25)),
 "H.264 4x4, filter": (x4("8x8dct=0"), (32, 38, 44)), "H.264 4x4, no filter": (x4("8x8dct=0:no-deblock=1"), (32, 38, 44)), "H.264 8x8 allowed": (x4("8x8dct=1"), (32, 38, 44)),
 "WebP (VP8), filter": (lambda x, q: pil(x, "WEBP", quality=q), (1, 10, 30)), "VP8 video": (lambda x, q: ff(x, "libvpx", ["-crf", str(q), "-b:v", "50M", "-qmin", str(q), "-qmax", str(q)], "ivf"), (40, 52, 63)),
 "MPEG-4": (lambda x, q: ff(x, "mpeg4", ["-q:v", str(q)], "avi"), (10, 20, 31)), "none": (lambda x, q: x, (0,))}
def picture():
    n = 1000; a = sum(gaussian_filter(rng.standard_normal((n, n)), s) * s ** 1.2 for s in (1, 2, 4, 9, 20, 60)); a = (a - a.mean()) / a.std(); t = [gaussian_filter(rng.standard_normal((n, n)), 40) for _ in range(2)]; t = [i / i.std() for i in t]
    return np.clip(np.stack([128 + 38 * (a + .25 * t[0]), 128 + 38 * a, 128 + 38 * (a + .25 * t[1])], 2), 0, 255).astype(np.uint8)[:H, :W].copy()
def finish(x, m):
    x = np.asarray(Image.fromarray(x).resize((1000, 1000), METHODS[m])); ycc = np.asarray(Image.fromarray(x).convert("YCbCr")).astype(float)
    q = np.quantile(ycc[..., 0], np.linspace(0, 1, 21)[1:-1]); g = np.linspace(5, 250, 20)[np.digitize(ycc[..., 0], q)].astype(np.uint8); return pil(np.dstack([g] * 3), "JPEG", quality=85)[..., 0].astype(float), np.floor(ycc[..., 1:] / 6)
def z(v, f, x0):
    v = clean(v)[0]; return (v * np.exp(-2j * np.pi * f * (np.arange(len(v)) + x0))).sum() * 1.0
def measure(steps, colour, N, cx):
    f = N / 1000; s = {k: z(steps, f / k, 1) for k in (2, 4, 8, 16)}; c = {k: z(colour, f / k, cx) for k in (4, 8, 16)}
    border = -np.angle(c[16]) * 16 / 2 / np.pi; mid = abs((np.degrees(-np.angle(s[4])) - border * 90 + 180) % 360 - 180); n = np.sqrt(1)
    s = {k: abs(v) * n * np.sqrt(1) for k, v in s.items()}; c = {k: abs(v) for k, v in c.items()}
    return s, c, mid, bool(s[4] >= 3 and s[4] >= 1.5 * s[8] and mid >= 90 and c[16] >= 3 and c[16] >= 1.5 * c[8])
say = lambda r: "steps 2:%4.1f 4:%4.1f 8:%4.1f 16:%4.1f  colour 4:%4.1f 8:%4.1f 16:%4.1f  middle %3.0f  %s" % (*r[0].values(), *r[1].values(), r[2], "PATTERN" if r[3] else "-")
def brill(Y, sat, N): return measure(profile(Y), np.minimum(sat, 120).mean(0)[1:], N, 1.5)
if __name__ == "__main__":

    P = posted(); Y = luma(P); sat = P.max(2) - P.min(2)
    for n, a, b, N in (("columns, rows 0-159", Y[:160], sat[:160], 907), ("columns, rows 160-999", Y[160:], sat[160:], 907), ("columns, all", Y, sat, 907), ("rows, all", Y.T, sat.T, 905)): print("BRILL %-22s" % n, say(brill(a, b, N)))
    X = [picture() for _ in range(8)]
    for name, (enc, qs) in CODECS.items():
        for q in qs:
            R = []
            for x in X:
                y = enc(x, q)
                for m in ("bilinear", "bicubic"):
                    g, c = finish(y, m); dc = lambda c, ax: (np.abs(np.diff(c, axis=ax)).sum(2) > 0).mean(0 if ax else 1); R.append((measure(profile(g), dc(c, 1), 907, 1), measure(profile(g.T), dc(c, 0), 905, 1)))
            med = lambda i: tuple({k: np.median([r[i][j][k] for r in R]) for k in R[0][i][j]} for j in (0, 1)) + (np.median([r[i][2] for r in R]), False)
            print("%-22s q %2d  pattern in both axes %2d of 16 | columns %s | rows middle %3.0f" % (name, q, sum(r[0][3] and r[1][3] for r in R), say(med(0))[:-1], med(1)[2]), flush=True)
