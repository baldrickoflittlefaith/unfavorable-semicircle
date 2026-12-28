"Shared by the scripts of this folder: test pictures, processes, statistics. Run everything from the project folder."
import numpy as np, io, os, sys
from PIL import Image
from scipy.ndimage import correlate, gaussian_filter as gf
H = "analysis/sharpened/"; I3 = np.zeros((3, 3)); I3[1, 1] = 1; o8 = -np.ones((3, 3)); o8[1, 1] = 8; o4 = np.array([[0, -1, 0], [-1, 4, -1], [0, -1, 0.]])
q8 = lambda a: np.clip(np.rint(a), 0, 255)
def each(a, f): return np.stack([f(a[..., k]) for k in range(3)], 2)
def times(a, K, n, cut=True):
    for _ in range(n): a = each(a, lambda c: correlate(c, K, mode="nearest")); a = q8(a) if cut else np.rint(a)
    return a
NAMES = "astronaut.png camera.png chelsea.png coffee.png coins.png hubble_deep_field.jpg ihc.png moon.png rocket.jpg retina.jpg grass.png gravel.png brick.png motorcycle_left.png china.jpg flower.jpg grace_hopper.jpg".split()
def photos(folders):
    out = {}
    for n in NAMES:
        p = next(d + "/" + n for d in folders if os.path.exists(d + "/" + n)); im = Image.open(p).convert("RGB")
        for s in (1, 2):
            a = np.asarray(im.resize((im.width // s, im.height // s), Image.BOX) if s > 1 else im).astype(float); h, w = a.shape[:2]; y, x = max(0, (h - 300) // 2), max(0, (w - 300) // 2); out[(n.split(".")[0], s)] = a[y:y + 300, x:x + 300]
    return out
def jpeg(a, q):
    b = io.BytesIO(); Image.fromarray(a.astype(np.uint8)).save(b, "JPEG", quality=q); return np.asarray(Image.open(b).convert("RGB")).astype(float)
def video(a):
    "8-bit YUV, limited range, and back"
    r, g, b = np.moveaxis(a, -1, 0); y = .299 * r + .587 * g + .114 * b; Y = np.rint(16 + y * 219 / 255); U = np.rint(128 + (b - y) / 1.772 * 224 / 255); V = np.rint(128 + (r - y) / 1.402 * 224 / 255)
    y = (Y - 16) * 255 / 219; u = (U - 128) * 255 / 224; v = (V - 128) * 255 / 224; return q8(np.stack([y + 1.402 * v, y - .344136 * u - .714136 * v, y + 1.772 * u], -1))
def dither(a):
    o = a.copy(); h, w = a.shape[:2]
    for y in range(h):
        for x in range(w):
            v = o[y, x].copy(); n = np.where(v > 127, 255., 0.); o[y, x] = n; e = v - n
            if x + 1 < w: o[y, x + 1] += e * 7 / 16
            if y + 1 < h:
                o[y + 1, x] += e * 5 / 16
                if x: o[y + 1, x - 1] += e * 3 / 16
                if x + 1 < w: o[y + 1, x + 1] += e / 16
    return o
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])
def processes():
    r = lambda a: np.random.default_rng(int(a.sum()) % 99991); P = {}
    P["untouched"] = [("none", lambda a: a), ("blur 0.7", lambda a: q8(each(a, lambda c: gf(c, .7)))), ("JPEG 50", lambda a: jpeg(a, 50))]
    f = lambda K, n: (lambda a: times(a, K, n))
    P["9/-1 once"] = [("9/-1 x1", f(I3 + o8, 1))]; P["9/-1 2-3"] = [(f"9/-1 x{n}", f(I3 + o8, n)) for n in (2, 3)]; P["9/-1 4-10"] = [(f"9/-1 x{n}", f(I3 + o8, n)) for n in (4, 6, 8, 10)]
    P["5/-1 once"] = [("5/-1 x1", f(I3 + o4, 1))]; P["5/-1 2-3"] = [(f"5/-1 x{n}", f(I3 + o4, n)) for n in (2, 3)]; P["5/-1 6-10"] = [(f"5/-1 x{n}", f(I3 + o4, n)) for n in (6, 10)]
    P["unsharp"] = [(f"unsharp {s}, {m}", (lambda s, m: lambda a: q8(a + m * (a - each(a, lambda c: gf(c, s)))))(s, m)) for s in (1, 2) for m in (1, 3)]
    P["edges"] = [("8/-1", f(o8, 1)), ("4/-1", f(o4, 1)), ("Sobel", lambda a: q8(each(a, lambda c: np.hypot(correlate(c, np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1.]])), correlate(c, np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1.]])))))), ("blur 1, 8/-1 x4", lambda a: q8(4 * each(a, lambda c: correlate(gf(c, 1), o8))))]
    P["noise"] = [(f"noise {s}", (lambda s: lambda a: q8(a + r(a).normal(0, s, a.shape)))(s)) for s in (10, 30, 60)] + [("single pixels 10%", lambda a: np.where(r(a).random(a.shape) < .1, r(a).integers(0, 2, a.shape) * 255., a))]
    P["posterised"] = [(f"{n} levels", (lambda n: lambda a: np.rint(np.rint(a / 255 * (n - 1)) * 255 / (n - 1)))(n)) for n in (2, 3, 4)]
    P["dithered"] = [("Floyd-Steinberg", dither), ("Bayer 4", lambda a: np.where(a > (np.tile(B4, (99, 99))[:a.shape[0], :a.shape[1], None] + .5) * 16, 255., 0.))]
    return P
FAMILY = lambda g: g.split(" ")[0]
LAGS = [(0, 1), (1, 0), (1, 1), (1, -1), (0, 2), (2, 0), (2, 2), (2, -2), (1, 2), (2, 1), (1, -2), (2, -1), (0, 3), (3, 0)]
def pair(a, dy, dx):
    h, w = a.shape[:2]; return (a[:h - dy, dx:], a[dy:, :w - dx]) if dx >= 0 else None
def two(a, dy, dx):
    h, w = a.shape[:2]
    return (a[:h - dy, :w - dx], a[dy:, dx:]) if dx >= 0 else (a[:h - dy, -dx:], a[dy:, :w + dx])
NAMESF = ["step 1", "diagonal 1", "step 2", "diagonal 2", "knight", "rows-columns 1", "rough", "power 0,1/2", "power 1/2,1/2", "at 0", "at 255", "middle", "stripes", "single", "flat", "channels"]
def stats(a, m):
    "a: h x w x 3 (values where m), m: shown"
    m = m.astype(float); a = np.where(m[..., None] > 0, a, 0).astype(float); n = m.sum(); mu = a.sum((0, 1)) / n; var = ((a - mu) ** 2 * m[..., None]).sum((0, 1)) / n; ch = np.flatnonzero(var > 4)
    if len(ch) == 0 or n < 100: return None
    out = []; D = {}
    for l in LAGS:
        p, q = two(a, *l); mp, mq = two(m, *l); w = mp * mq; D[l] = ((p - q) ** 2 * w[..., None]).sum((0, 1)) / w.sum() if w.sum() > 30 else np.full(3, np.nan)
    M = lambda *L: np.nanmean([D[l] for l in L], 0); ref = np.maximum(M((0, 3), (3, 0)), .5); lg = lambda v: np.log2(np.maximum(v, .1))
    s1, d1, s2, d2, k = M((0, 1), (1, 0)), M((1, 1), (1, -1)), M((0, 2), (2, 0)), M((2, 2), (2, -2)), M((1, 2), (2, 1), (1, -2), (2, -1)); d0 = lambda v: np.where(np.isnan(v), ref, v); s1, d1, s2, d2, k = map(d0, (s1, d1, s2, d2, k))
    # spectrum from likenesses (structure function), window .75 .5 (cosine) along each axis
    c = lambda y, x: {(0, 0): 0 * ref, (0, 1): s1, (1, 1): d1, (0, 2): s2, (1, 2): k, (2, 2): d2}[tuple(sorted((abs(y), abs(x))))]; W = [1, .75, .25]
    def power(u, v): return -sum(W[abs(y)] * W[abs(x)] * c(y, x) * np.cos(2 * np.pi * (u * y + v * x)) for y in range(-2, 3) for x in range(-2, 3)) / 2
    mid = np.maximum(power(.25, .25), .02 * ref)
    f = [lg(s1 / ref), lg(d1 / ref), lg(s2 / ref), lg(d2 / ref), lg(k / ref), np.abs(lg(d0(D[(0, 1)]) / d0(D[(1, 0)]))), ref / (2 * var), lg(np.maximum(power(0, .5), .02 * ref) / mid), lg(np.maximum(power(.5, .5), .02 * ref) / mid)]
    sh = m > 0; f += [((a <= 3) & sh[..., None]).sum((0, 1)) / n, ((a >= 252) & sh[..., None]).sum((0, 1)) / n, ((a > 25) & (a < 230) & sh[..., None]).sum((0, 1)) / n]
    C, L, R, U, V = a[1:-1, 1:-1], a[1:-1, :-2], a[1:-1, 2:], a[:-2, 1:-1], a[2:, 1:-1]; ok = m[1:-1, 1:-1] * m[1:-1, :-2] * m[1:-1, 2:] * m[:-2, 1:-1] * m[2:, 1:-1]; no = max(ok.sum(), 1); dl, dr, du, dv = C - L, C - R, C - U, C - V
    def stripe(p, q, r, s): t = np.minimum(np.abs(p), np.abs(q)); return (p * q > 0) & (t > 25) & (np.maximum(np.abs(r), np.abs(s)) < t / 4)
    f.append(((stripe(du, dv, dl, dr) | stripe(dl, dr, du, dv)) * ok[..., None]).sum((0, 1)) / no)
    al = np.stack([dl, dr, du, dv]); f.append((((al > 25).all(0) | (al < -25).all(0)) * ok[..., None]).sum((0, 1)) / no)
    b = np.stack([a[:-1, :-1], a[1:, :-1], a[:-1, 1:], a[1:, 1:]]); o2 = m[:-1, :-1] * m[1:, :-1] * m[:-1, 1:] * m[1:, 1:]; f.append((((b.max(0) - b.min(0)) <= 3) * o2[..., None]).sum((0, 1)) / max(o2.sum(), 1))
    F = np.array([x[ch].mean() for x in f]); g = (C - (L + R + U + V) / 4)[ok > 0]; cc = [np.corrcoef(g[:, i], g[:, j])[0, 1] for i, j in ((0, 1), (1, 2), (0, 2)) if g.shape[0] > 50 and g[:, i].std() > .5 and g[:, j].std() > .5]
    if ok.sum() < 200: F[12:14] = np.nan
    if o2.sum() < 200: F[14] = np.nan
    return np.r_[F, np.mean(cc) if cc else np.nan]
def real():
    Z = np.load("analysis/shared-sources/set.npz"); out = {k: (np.maximum(Z[k], 0).astype(float), Z[k][..., 0] >= 0) for k in Z.files}
    g = np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(float); out["GOLDEN 2022"] = (g, np.ones(g.shape[:2], bool)); return out
