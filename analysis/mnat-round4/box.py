"""box.py : values from 0 to 255 out of an overloaded sound. Accelerated least squares, one-sided error at the limits.
Method after mnat, src/verify/hull_ue4.rs (MIT licence, Copyright (c) 2026 MaheshNat). New implementation in PyTorch: several windows at once, gain, known values, a free slow layer, and cut-off samples told by the model."""
import numpy as np, torch
from scipy.io import wavfile
import warnings; warnings.filterwarnings("ignore")
dev = "cuda" if torch.cuda.is_available() else "cpu"; torch.set_num_threads(1); OS = 4
def load(f, ch=0):
    r, x = wavfile.read(f, mmap=True); return (x if x.ndim == 1 else x[:, ch]), r
def at(x, t, half=16):
    """band-limited reading of x at the fractional places t"""
    k0 = int(t.min()) - half - 2; y = np.zeros(int(t.max()) + half + 3 - k0); a = max(k0, 0); b = min(k0 + len(y), len(x)); y[a - k0:b - k0] = x[a:b]; u = t - k0; k = np.floor(u).astype(int); f = u - k
    return sum(y[k + i] * np.sinc(f - i) * np.cos(np.pi * (f - i) / (2 * half + 2)) ** 2 for i in range(-half, half + 1))
def grid(x, r, t0, rate, m): return at(x, (t0 + np.arange(m * OS) / (rate * OS)) * r) * 128 + 128
class Box:
    def __init__(s, m, cut=.98, soft=.04, H=None):
        s.m = m; s.n = n = 1 << int(np.ceil(np.log2(m * OS + 800))); f = 2 * OS * np.arange(n // 2 + 1) / n; H = np.interp(f, *H) * OS if H is not None else OS * .5 * (1 - np.cos(np.pi * np.clip((cut - f) / soft, 0, 1))); s.f = f; s.H = torch.tensor(H, dtype=torch.float32, device=dev)
    def F(s, v): return torch.fft.irfft(torch.fft.rfft(v, s.n) * s.H, s.n)
    def model(s, b, g=1., c=128.):
        u = torch.zeros(*b.shape[:-1], s.n, device=dev); u[..., :s.m * OS:OS] = g * (b - 128); return s.F(u)[..., :s.m * OS] + c
    def err(s, q, z, lo, hi, near, bymodel):
        e = q - z
        if bymodel: return torch.where((q < lo) & (z < lo + near), 0 * e, torch.where((q > hi) & (z > hi - near), 0 * e, e))
        return torch.where(z < lo + 4, e.clamp(min=0), torch.where(z > hi - 5, e.clamp(max=0), e))
    def solve(s, z, g=1., c=128., it=400, pull=.02, lo=0., hi=255., near=15., switch=150, known=None, b=None, top=255.):
        """z: (windows, m*OS). known: values, NaN where free. -> bytes, misfit in bytes, model"""
        z = torch.as_tensor(z, dtype=torch.float32, device=dev); z = z[None] if z.ndim == 1 else z; b = ((z[:, ::OS] - c) / g + 128).clamp(0, top) if b is None else b.clone(); K = None
        if known is not None: K = torch.as_tensor(known, dtype=torch.float32, device=dev); K = K[None] if K.ndim == 1 else K; free = torch.isnan(K); b = torch.where(free, b, K)
        y = b.clone(); t = 1.
        for i in range(it):
            e = s.err(s.model(y, g, c), z, lo, hi, near, i > switch); E = torch.zeros(len(z), s.n, device=dev); E[:, :s.m * OS] = e; G = g * s.F(E)[:, :s.m * OS:OS]; nw = (y - (G + pull) / (1.1 * OS * g * g)).clamp(0, top)
            if K is not None: nw = torch.where(free, nw, K)
            t2 = .5 * (1 + np.sqrt(1 + 4 * t * t)); y = nw + (t - 1) / t2 * (nw - b); b = nw; t = t2
        q = s.model(b, g, c); return b, (s.err(q, z, lo, hi, near, True) ** 2).mean(1).sqrt() / g, q
