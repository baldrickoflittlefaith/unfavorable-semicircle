"""The search of CHECKS.txt: a picture with holes against a map, at every place, turn, scale, mirrored or not. Whole picture and both halves at once."""
import os, sys, time, numpy as np, torch, torch.nn.functional as Fn
from scipy import ndimage as N
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
from tiles import *
torch.cuda.set_per_process_memory_fraction(3 / 16.); G = "cuda"; K = 1 / np.cos(np.radians(54.)); fft = torch.fft
def tens(a): return torch.from_numpy(np.asarray(a, np.float32)).to(G)
def bring():
    x = np.fromfile(ROOT + "/viewer/composites/one-offs/bring.rgb", np.uint8).reshape(-1, 3).astype(np.float32); g = np.zeros((147 * 147, 3), np.float32); k = np.arange(10805) * 2; g[k] = x[:10805]
    m = np.zeros(147 * 147, bool); m[k] = True; return g.reshape(147, 147, 3).mean(2), m.reshape(147, 147)
class Picture:
    "grey, usable places -> band-passed picture and its two halves"
    def __init__(S, a, m, lo, hi):
        S.H, S.W = a.shape; m = m.astype(np.float32); a = np.where(m > 0, a, 0).astype(np.float32); g = lambda s: N.gaussian_filter(a, s, mode="constant") / np.maximum(N.gaussian_filter(m, s, mode="constant"), 1e-3)
        S.lo, S.hi = lo, hi; b = g(lo) - g(hi); M = (N.gaussian_filter(m, lo) > .3 * m.mean()).astype(np.float32); S.full = M.mean() > .995; M = np.ones_like(M) if S.full else M; side = np.arange(S.W) < S.W / 2; S.t = []
        for u in (side, ~side):
            q = M * u; b = np.where(q > 0, b - (b * q).sum() / q.sum(), b)
        S.b = b / np.sqrt((b * b * M).sum() / M.sum()); S.M = M; S.side = side; S.rad = np.hypot(S.H, S.W) / 2
        S.stack = tens(np.stack([S.b * M * side, S.b * M * ~side, M * side, M * ~side]))[None]
    def turned(S, a, mir, n):
        "On an n x n grid of 2 pixels, middle at 0, 0 (wrapped): two complex arrays (left + i right) of the picture and of its mask."
        r = int(S.rad / 2) + 2; o = torch.arange(-r, r + 1, device=G, dtype=torch.float32) * 2; y, x = torch.meshgrid(o, o, indexing="ij"); c, d = np.cos(np.radians(a)), np.sin(np.radians(a))
        u, v = c * x + d * y, -d * x + c * y; u = -u if mir else u                    # map offset -> picture offset
        p = Fn.grid_sample(S.stack, torch.stack([2 * u / S.W, 2 * v / S.H], -1)[None], align_corners=False, padding_mode="zeros")[0]; z = torch.zeros(4, n, n, device=G); z[:, :2 * r + 1, :2 * r + 1] = p; z = torch.roll(z, (-r, -r), (1, 2)); return torch.complex(z[0], z[1]), torch.complex(z[2], z[3])
class Map:
    "a single-channel uint8 map in Web Mercator: a[row, col], corner x0, y0 and pixel size in Mercator metres; reduced copies"
    def __init__(S, a, x0, y0, r): 
        S.x0, S.y0, S.r = x0, y0, r; S.lev = [a.astype(np.float32) if a.dtype != np.uint8 else a]
        while min(S.lev[-1].shape) > 600:
            p = S.lev[-1]; q = p[:p.shape[0] // 2 * 2, :p.shape[1] // 2 * 2]; o = np.empty((q.shape[0] // 2, q.shape[1] // 2), np.float32 if a.dtype != np.uint8 else np.uint8)
            for i in range(0, len(o), 1024): w = q[2 * i:2 * i + 2048].astype(np.float32); o[i:i + 1024] = (w[::2, ::2] + w[1::2, ::2] + w[::2, 1::2] + w[1::2, 1::2]) / 4
            S.lev.append(o)
    def patch(S, x, y, s, n, lo):
        "n x n samples 2 pixels (2s) apart, first sample at Mercator x, y (going east and south); s = Mercator metres a picture pixel; smoothed by lo pixels."
        k = 0
        while k + 1 < len(S.lev) and S.r * 2 ** (k + 1) <= s: k += 1
        r = S.r * 2 ** k; A = S.lev[k]; c0, w0 = (x - S.x0) / r - .5, (S.y0 - y) / r - .5; q = 2 * s / r; sg = lo * s / r; pad = int(4 * sg) + 2
        i0, j0 = int(np.floor(w0)) - pad, int(np.floor(c0)) - pad; L = int(np.ceil(n * q)) + 2 * pad + 2; ii, jj = np.clip(np.arange(i0, i0 + L), 0, A.shape[0] - 1), np.clip(np.arange(j0, j0 + L), 0, A.shape[1] - 1)
        P = tens(A[ii[0]:ii[-1] + 1, jj[0]:jj[-1] + 1])[None, None]; P = Fn.pad(P, (int((np.arange(j0, j0 + L) < 0).sum()), int((np.arange(j0, j0 + L) >= A.shape[1]).sum()), int((np.arange(i0, i0 + L) < 0).sum()), int((np.arange(i0, i0 + L) >= A.shape[0]).sum())), mode="replicate")
        h = int(4 * sg) + 1; g = torch.exp(-torch.arange(-h, h + 1, device=G, dtype=torch.float32) ** 2 / (2 * sg * sg)); g /= g.sum(); P = Fn.conv2d(Fn.conv2d(P, g[None, None, None], padding=(0, h)), g[None, None, :, None], padding=(h, 0))
        o = torch.arange(n, device=G, dtype=torch.float32) * q; v, u = (o + w0 - i0 + .5) * 2 / P.shape[2] - 1, (o + c0 - j0 + .5) * 2 / P.shape[3] - 1; v, u = torch.meshgrid(v, u, indexing="ij"); return Fn.grid_sample(P, torch.stack([u, v], -1)[None], align_corners=False, padding_mode="border")[0, 0]
class Block:
    "one stretch of map at one scale, ready to be compared"
    def __init__(S, mp, x, y, s, n, lo, hi, floor=None):
        p = mp.patch(x, y, s, n, lo); f = fft.fftfreq(n, device=G); f2 = f[:, None] ** 2 + f[None] ** 2; hp = 1 - torch.exp(-2 * np.pi ** 2 * (hi / 2) ** 2 * f2)        # hi less nothing: lo is already in
        p = fft.ifft2(fft.fft2(p - p.mean()) * hp).real; S.n = n; S.en = {}; S.FI = fft.fft2(p); S.F2 = fft.fft2(p * p); S.var = float((p * p).mean()); S.floor = S.var if floor is None else floor
    def likeness(S, pic, a, mir):
        "left, right, whole: likeness for the picture's middle on every sample"
        T, M = pic.turned(a, mir, S.n); c = fft.ifft2(S.FI * neg(fft.fft2(T))); swap = bool(mir) != (a >= 180); key = a % 180        # real map with (left + i right) = left + i right
        if key not in S.en:                                                 # the variance under each half; a full square mirrored or turned by 180 degrees only swaps its halves
            if not pic.full or len(S.en) > 1: S.en.clear()
            if swap: M = torch.complex(M.imag, M.real)
            FM = neg(fft.fft2(M)); e = fft.ifft2(S.F2 * FM); m = fft.ifft2(S.FI * FM); nl, nr = M.real.sum(), M.imag.sum(); fl = .1 * S.floor
            S.en[key] = (e.real - m.real ** 2 / nl).clamp_min(fl * nl), (e.imag - m.imag ** 2 / nr).clamp_min(fl * nr)
        vl, vr = S.en[key][::-1] if swap else S.en[key]
        if not pic.full: S.en.clear()
        tl, tr = (T.real ** 2).sum(), (T.imag ** 2).sum()
        return c.real / (tl * vl).sqrt(), c.imag / (tr * vr).sqrt(), (c.real + c.imag) / ((tl + tr) * (vl + vr)).sqrt()
def neg(F): return torch.roll(torch.flip(F, (0, 1)), (1, 1), (0, 1))                # transform of t(-x): turns a convolution into a correlation, left and right stay apart
