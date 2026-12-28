"""Second script, processor only (numpy, scipy, Pillow; nothing shared with lib.py): repeats one comparison and reads the halves.
verify(target 512x512, picture file, channel, filter 0-6, repeats or size, turn, fine?) -> best place over all shifts, whole and half likeness, sign.
A (d, place) given by the search is also read directly."""
import numpy as np; from scipy import ndimage as nd; from PIL import Image
def chan(a, name): a = a.astype(np.float64); return a[..., 3 if a.shape[2] == 4 else 1] if name == "alpha" else a[..., :3].mean(2) if name == "grey" and a.shape[2] >= 3 else a[..., "RGB".index(name)] if name in "RGB" else a[..., 0]
def edge(x, w):
    if w == 0: return x
    if w == 1: e = np.hypot(nd.sobel(x, 0, mode="wrap"), nd.sobel(x, 1, mode="wrap"))
    elif w in (2, 3, 4): l = nd.laplace(x, mode="wrap"); e = abs(l) if w == 2 else l if w == 3 else -l
    elif w == 5: e = abs(nd.gaussian_filter(x, 1, mode="wrap") - nd.gaussian_filter(x, 2, mode="wrap"))
    else: e = nd.maximum_filter(x, 3, mode="wrap") - nd.minimum_filter(x, 3, mode="wrap")
    lo, hi = np.quantile(e, [.83, .97]); return np.minimum(e, hi).clip(lo) - lo
def white(x, lo, hi, per=1.):
    f = np.fft.fft2(x - x.mean()); n = x.shape[0]; r = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)); b = r.round().astype(int); p = np.bincount(b.ravel(), (abs(f) ** 2).ravel()) / np.bincount(b.ravel())
    return np.fft.ifft2(f / np.sqrt(p[b] + 1e-12) * ((r >= lo * per) & (r <= hi * per))).real
def cc(a, b): a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-30))
def verify(g, path, channel, which, k, size, turn, res, place, sign):
    """k repeats (stage A) or size in pixels (stage B; k = None)"""
    x = chan(np.load(path), channel); m = -(-512 // k) if k else size; m = m if m <= 512 else round(m / 8) * 8; x = np.asarray(Image.fromarray(x.astype(np.float32)).resize((m, m), Image.BILINEAR), np.float64); e = edge(x, which); band = (6, 220) if res == "fine" else (6, 100)
    if m <= 512: r = -(-512 // m); e = np.tile(e, (r, r))[:512, :512]
    s = white(e, *band, per=max(1, m / 512)); t = np.rot90(g if turn < 4 else g[:, ::-1], turn % 4); t = white(t, *band); M = s.shape[0]
    c = np.fft.ifft2(np.fft.fft2(s) * np.conj(np.fft.fft2(t, (M, M)))).real * sign
    if M > 512: box = np.zeros((M, M)); box[:512, :512] = 1; en = np.fft.ifft2(np.fft.fft2(s * s) * np.conj(np.fft.fft2(box))).real; c = c / np.sqrt(np.maximum(en, .1 * en.mean()))
    d = np.unravel_index(c.argmax(), c.shape); o = {}
    for name, q in (("own best place", d), ("place of the search", place)):
        if name[0] == "p": q = max(((q[0] + i, q[1] + j) for i in range(-2, 3) for j in range(-2, 3)), key=lambda q: c[q[0] % M, q[1] % M])
        w = np.roll(s, (-q[0], -q[1]), (0, 1))[:512, :512]; o[name] = (tuple(int(v) % M for v in q), round(sign * cc(w, t), 4), [round(sign * cc(w[y], t[y]), 4) for y in (np.s_[:, :256], np.s_[:, 256:], np.s_[:256], np.s_[256:])])
    return o
def passes(whole, halves, res, factor):
    """mark (2): every half at least half the whole likeness and at least 4 times usual luck for a half. factor: repeats, or size below 1"""
    n = np.pi * ((220 if res == "fine" else 100) ** 2 - 36) / 2; return all(h >= whole / 2 and h * np.sqrt(n) * factor >= 4 for h in halves)
