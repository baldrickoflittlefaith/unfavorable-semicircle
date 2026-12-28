"""Shared helpers: read .rgb/.col sample files, find row widths, wrap, enhance, save."""
import numpy as np
from PIL import Image


def load(paths):
    return np.concatenate([np.fromfile(p, np.uint8).reshape(-1, 3) for p in paths]).astype(np.float32)


def autocorr(y, longest, highpass=0):
    """Mean over channels of the normalised autocorrelation at lags 0..longest."""
    y = np.asarray(y, np.float32)
    if y.ndim == 1:
        y = y[:, None]
    if highpass:
        k = highpass
        c = np.cumsum(np.pad(y, ((k + 1, k), (0, 0)), mode="edge"), 0, dtype=np.float64)
        y = y - ((c[2 * k + 1:] - c[:-2 * k - 1]) / (2 * k + 1)).astype(np.float32)
    y = y - y.mean(0)
    n = len(y)
    longest = min(longest, n - 2)
    m = 1 << (n + longest).bit_length()
    out = 0
    for c in range(y.shape[1]):
        a = np.fft.irfft(np.abs(np.fft.rfft(y[:, c], m)) ** 2, m)[:longest + 1]
        if a[0] > 0:
            out = out + a / a[0]
    return out / y.shape[1] * n / np.arange(n, n - longest - 1, -1)


def wrap(px, w, start=0, rows=None, columns=None):
    """Rows of length w (may be fractional): row r starts at sample round(start + r*w)."""
    n = len(px)
    columns = columns or int(np.ceil(w))
    rows = rows or int(np.ceil((n - start) / w))
    idx = np.round(start + np.arange(rows)[:, None] * w).astype(int) + np.arange(columns)
    out = np.zeros((rows, columns) + px.shape[1:], np.float32)
    ok = (idx >= 0) & (idx < n)
    out[ok] = px[idx[ok]]
    return out


def levels(im, lo=1, hi=99, per_channel=True):
    a = im.reshape(-1, im.shape[-1]) if im.ndim == 3 else im.reshape(-1, 1)
    ax = 0 if per_channel else None
    l, h = np.percentile(a, lo, axis=ax), np.percentile(a, hi, axis=ax)
    return np.clip((im - l) / np.maximum(h - l, 1e-6), 0, 1)


def save(im, path, zoom=1, size=None, smooth=False):
    """im in 0..1, grey or RGB."""
    p = Image.fromarray((np.clip(im, 0, 1) * 255).round().astype(np.uint8))
    if size:
        p = p.resize(size, Image.LANCZOS if smooth else Image.NEAREST)
    elif zoom != 1:
        p = p.resize((round(p.width * zoom), round(p.height * zoom)), Image.LANCZOS if smooth else Image.NEAREST)
    p.save(path)
    return p.size


def blur(im, s):
    """Gaussian blur by FFT-free separable convolution."""
    if s <= 0:
        return im
    r = int(3 * s + 1)
    k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * s * s)); k /= k.sum()
    for ax in (0, 1):
        im = np.apply_along_axis(lambda v: np.convolve(np.pad(v, r, mode="reflect") if len(v) > r else np.pad(v, r, mode="edge"), k, "valid"), ax, im)
    return im
