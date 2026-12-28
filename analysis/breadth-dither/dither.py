"""Candidate processes. All work on pictures of 0 to 1, rows x columns x 3."""
import numpy as np
from numba import njit
K8 = np.array([[r, g, b] for r in (0, 1) for g in (0, 1) for b in (0, 1)], float)
VGA = np.array([[0, 0, 0], [128, 0, 0], [0, 128, 0], [128, 128, 0], [0, 0, 128], [128, 0, 128], [0, 128, 128], [192, 192, 192], [128, 128, 128], [255, 0, 0], [0, 255, 0], [255, 255, 0], [0, 0, 255], [255, 0, 255], [0, 255, 255], [255, 255, 255]]) / 255
KER = {"Floyd-Steinberg": ([[0, 1, 7], [1, -1, 3], [1, 0, 5], [1, 1, 1]], 16), "Jarvis-Judice-Ninke": ([[0, 1, 7], [0, 2, 5], [1, -2, 3], [1, -1, 5], [1, 0, 7], [1, 1, 5], [1, 2, 3], [2, -2, 1], [2, -1, 3], [2, 0, 5], [2, 1, 3], [2, 2, 1]], 48),
 "Stucki": ([[0, 1, 8], [0, 2, 4], [1, -2, 2], [1, -1, 4], [1, 0, 8], [1, 1, 4], [1, 2, 2], [2, -2, 1], [2, -1, 2], [2, 0, 4], [2, 1, 2], [2, 2, 1]], 42), "Burkes": ([[0, 1, 8], [0, 2, 4], [1, -2, 2], [1, -1, 4], [1, 0, 8], [1, 1, 4], [1, 2, 2]], 32), "Atkinson": ([[0, 1, 1], [0, 2, 1], [1, -1, 1], [1, 0, 1], [1, 1, 1], [2, 0, 1]], 8),
 "Sierra": ([[0, 1, 5], [0, 2, 3], [1, -2, 2], [1, -1, 4], [1, 0, 5], [1, 1, 4], [1, 2, 2], [2, -1, 2], [2, 0, 3], [2, 1, 2]], 32), "Sierra 2 rows": ([[0, 1, 4], [0, 2, 3], [1, -2, 1], [1, -1, 2], [1, 0, 3], [1, 1, 2], [1, 2, 1]], 16), "Sierra Lite": ([[0, 1, 2], [1, -1, 1], [1, 0, 1]], 4), "false Floyd-Steinberg": ([[0, 1, 3], [1, 0, 3], [1, 1, 2]], 8), "right only": ([[0, 1, 1]], 1), "down only": ([[1, 0, 1]], 1)}
@njit
def _ed(a, pal, k, w, snake, clip):
    h, n, _ = a.shape; b = a.copy(); out = np.zeros((h, n), np.int64)
    for y in range(h):
        back = snake and y % 2 == 1
        for i in range(n):
            x = n - 1 - i if back else i; c = b[y, x].copy()
            if clip:
                for q in range(3): c[q] = min(1., max(0., c[q]))
            best = 1e9; j = 0
            for p in range(len(pal)):
                d = (c[0] - pal[p, 0]) ** 2 + (c[1] - pal[p, 1]) ** 2 + (c[2] - pal[p, 2]) ** 2
                if d < best: best = d; j = p
            out[y, x] = j
            for m in range(len(k)):
                yy = y + k[m, 0]; xx = x + (-k[m, 1] if back else k[m, 1])
                if yy < h and 0 <= xx < n:
                    for q in range(3): b[yy, xx, q] += (c[q] - pal[j, q]) * w[m]
    return out
def diffuse(a, pal=K8, name="Floyd-Steinberg", snake=False, clip=False):
    k, d = KER[name]; k = np.array(k); return pal[_ed(np.ascontiguousarray(a, float), pal, k, k[:, 2] / d, snake, clip)]
def bayer(n): m = np.zeros((1, 1)); [m := np.block([[4 * m, 4 * m + 2], [4 * m + 3, 4 * m + 1]]) for _ in range(int(np.log2(n)))]; return (m + .5) / n ** 2
def nearest(a, pal): return pal[((a[:, :, None] - pal) ** 2).sum(3).argmin(2)]
def ordered(a, n, pal=K8, step=1., other=False):
    h, w, _ = a.shape; t = np.tile(bayer(n), (h // n + 1, w // n + 1))[:h, :w] - .5; t = np.stack([t, np.roll(t, 1, 0), np.roll(t, 1, 1)], 2) if other else t[..., None]; return nearest(a + step * t, pal)
def noise(a, rng, pal=K8, step=1., other=False): return nearest(a + step * (rng.random(a.shape if other else a.shape[:2] + (1,)) - .5), pal)
KER["three below, equal"] = ([[1, -1, 1], [1, 0, 1], [1, 1, 1]], 3); KER["three below, 1-2-1"] = ([[1, -1, 1], [1, 0, 2], [1, 1, 1]], 4)
@njit
def _lab(r, g, b, o):
    v = np.empty(3); c = (min(1., max(0., r)), min(1., max(0., g)), min(1., max(0., b))); l = [(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c]
    X = (.4124 * l[0] + .3576 * l[1] + .1805 * l[2]) / .9505; Y = .2126 * l[0] + .7152 * l[1] + .0722 * l[2]; Z = (.0193 * l[0] + .1192 * l[1] + .9505 * l[2]) / 1.089
    f = [(t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116) for t in (X, Y, Z)]; o[0] = 116 * f[1] - 16; o[1] = 500 * (f[0] - f[1]); o[2] = 200 * (f[1] - f[2])
@njit
def _gimp(a, pal):
    """Floyd-Steinberg there and back, nearest colour in L*a*b*, corrected values clipped"""
    h, n, _ = a.shape; b = a.copy(); out = np.zeros((h, n), np.int64); L = np.zeros((len(pal), 3)); t = np.zeros(3); w = ((0, 1, 7 / 16), (1, -1, 3 / 16), (1, 0, 5 / 16), (1, 1, 1 / 16))
    for p in range(len(pal)): _lab(pal[p, 0], pal[p, 1], pal[p, 2], L[p])
    for y in range(h):
        d = -1 if y % 2 else 1
        for i in range(n):
            x = i if d == 1 else n - 1 - i; c = b[y, x].copy()
            for q in range(3): c[q] = min(1., max(0., c[q]))
            _lab(c[0], c[1], c[2], t); best = 1e9; j = 0
            for p in range(len(pal)):
                e = (t[0] - L[p, 0]) ** 2 + (t[1] - L[p, 1]) ** 2 + (t[2] - L[p, 2]) ** 2
                if e < best: best = e; j = p
            out[y, x] = j
            for dy, dx, k in w:
                yy, xx = y + dy, x + d * dx
                if yy < h and 0 <= xx < n:
                    for q in range(3): b[yy, xx, q] += (c[q] - pal[j, q]) * k
    return out
def gimp(a, pal=K8): return pal[_gimp(np.ascontiguousarray(a, float), pal)]
@njit
def _steps(a, k, w, snake):
    """error diffusion to whole numbers, each channel alone"""
    h, n, _ = a.shape; b = a.copy(); out = np.zeros(a.shape)
    for y in range(h):
        back = snake and y % 2 == 1
        for i in range(n):
            x = n - 1 - i if back else i
            for q in range(3):
                v = np.floor(b[y, x, q] + .5); out[y, x, q] = v; e = b[y, x, q] - v
                for m in range(len(k)):
                    yy = y + k[m, 0]; xx = x + (-k[m, 1] if back else k[m, 1])
                    if yy < h and 0 <= xx < n: b[yy, xx, q] += e * w[m]
    return out
def steps(a, name, snake=False): k, d = KER[name]; k = np.array(k); return _steps(np.ascontiguousarray(a, float), k, k[:, 2] / d, snake)
def blender(a): h, w, _ = a.shape; y, x = np.mgrid[:h, :w]; v = np.sin((x / w).astype(np.float32) * np.float32(12.9898) + (y / h).astype(np.float32) * np.float32(78.233)) * np.float32(43758.5453); return np.floor(a + 255 * .005 * (v - np.floor(v))[..., None] + .5)
def ycc(a, k=0.): y = np.rint(a @ np.array([.299, .587, .114])); cb = np.rint(.564 * (a[..., 2] - y)); cr = np.rint(.713 * (a[..., 0] - y)); return np.rint(np.stack([y + 1.402 * cr, y - .344 * cb - .714 * cr, y + 1.772 * cb], 2))
def profile(a, rng):
    """8-bit grey table for each channel: gamma curves that differ by a little"""
    v = np.clip(np.rint(a), 0, 255) / 255; return np.rint(255 * np.stack([v[..., q] ** g for q, g in enumerate(1 + rng.uniform(-.006, .006, 3))], 2))
