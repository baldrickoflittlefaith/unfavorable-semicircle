"""transfer.py: the measure of CHECKS.txt, used by run.py. A LAYER is a run of known bytes: values z, first value at sample p0 (may be a fraction), P samples a value."""
import numpy as np
from scipy.signal import czt
from rules import RULES, H, curve
def spectrum(v, step, f0, df, n, start=0.): f = f0 + df * np.arange(n); return czt(v, n, np.exp(-2j * np.pi * df * step), np.exp(2j * np.pi * f0 * step)) * np.exp(-2j * np.pi * f * start)       # sum v[k] exp(-2 pi i f (start + k step)); f in turns a sample
def taper(t, T, e): return np.clip(np.minimum(t, T - t) / (e * T), 0, 1) if e else np.where((t >= 0) & (t <= T), 1., 0.)
def gather(x, layers, windows, f0, df, n, e):
    """sums over windows (first sample, length): X Z*, Z Z*, |X|^2, for all layers at once"""
    L = len(layers); A = np.zeros((n, L), complex); B = np.zeros((n, L, L), complex); C = np.zeros(n)
    for a, T in windows:
        t = np.arange(T); w = np.sin(np.pi / 2 * taper(t, T, e)) ** 2; X = spectrum(x[a:a + T] * w, 1, f0, df, n); C += np.abs(X) ** 2; Z = []
        for z, p0, P in layers: k = np.arange(max(0, int(np.ceil((a - p0) / P))), min(len(z), int((a + T - 1 - p0) / P) + 1)); s = p0 + k[0] * P - a if len(k) else 0; Z.append(spectrum(z[k] * np.sin(np.pi / 2 * taper(s + (k - k[0]) * P, T, e)) ** 2, P, f0, df, n, s) if len(k) else np.zeros(n, complex))
        Z = np.stack(Z, 1); A += X[:, None] * Z.conj(); B += Z[:, :, None] * Z[:, None, :].conj()
    return A, B, C
def solve(A, B): L = A.shape[1]; r = 1e-9 * np.trace(B, axis1=1, axis2=2).real / L + 1e-30; h = np.linalg.solve(np.swapaxes(B, 1, 2) + r[:, None, None] * np.eye(L), A[:, :, None])[:, :, 0]; return h, 1 / np.maximum(np.linalg.inv(B + r[:, None, None] * np.eye(L))[:, np.arange(L), np.arange(L)].real, 1e-30)
def bins(h, w, f, P, du=.01, lo=.02, hi=1.3):
    """strength in steps of du in u, after the delay left over is taken off (one straight line of phase, fitted between u = 0.2 and 0.6)"""
    u = f * 2 * P; m = (u > .2) & (u < .6); T = np.arange(-60, 60.01, .02); g = h[m] * w[m]; q = [abs((g[None] * np.exp(2j * np.pi * f[m][None] * t[:, None])).sum(1)) for t in np.array_split(T, 60)]; t = T[int(np.concatenate(q).argmax())]; y = h * np.exp(2j * np.pi * f * t); c = np.arange(lo, hi + 1e-9, du); i = np.round((u - lo) / du).astype(int); ok = (i >= 0) & (i < len(c)); W = np.bincount(i[ok], w[ok], len(c)); S = np.bincount(i[ok], (y * w).real[ok], len(c)) + 1j * np.bincount(i[ok], (y * w).imag[ok], len(c)); return c, np.abs(S) / W, t
def smear(name, w, f, P, du=.01, lo=.02, hi=1.3): u = f * 2 * P; c = np.arange(lo, hi + 1e-9, du); i = np.round((u - lo) / du).astype(int); ok = (i >= 0) & (i < len(c)); g = np.arange(0, 1.4, .0005); v = np.interp(u, g, CURVES[name]); return np.abs(np.bincount(i[ok], (v * w)[ok], len(c)) / np.bincount(i[ok], w[ok], len(c)))
CURVES = {n: H(n, np.arange(0, 1.4, .0005)) for n in RULES}; dB = lambda v: 20 * np.log10(np.abs(v) + 1e-12)
def fit(c, m, floor, cand, lo=.3):
    """d for each rule: root mean square difference in dB, both cut off at floor + 6 dB, the loudness free. m, floor in dB; cand: name -> curve"""
    k = c >= lo - 1e-9; r = {}
    for n, y in cand.items():
        y = dB(y); s = np.median((m - y)[(c >= .1) & (c <= .5)]); G = s + np.arange(-3, 3.001, .02); F = floor + 6; e = np.maximum(m[k], F)[None] - np.maximum(y[k][None] + G[:, None], F); d = np.sqrt((e ** 2).mean(1)); i = int(d.argmin()); r[n] = (float(d[i]), float(G[i]))
    return r
def falls(c, m, lev): b = np.median(m[(c >= .1) & (c <= .4)]); i = np.flatnonzero((m - b < lev) & (c > .4)); return float("nan") if not len(i) else float(np.interp(-lev, [b - m[i[0] - 1], b - m[i[0]]], [c[i[0] - 1], c[i[0]]]))
def synth(name, z, p0, P, N):
    """sound of N samples made by a calculated rule"""
    t, h, d = curve(name); W = int(np.ceil(t[-1])) + 1; x = np.zeros(N); sg = 1 / (h.sum() * d); pad = np.r_[np.zeros(W), z, np.zeros(W + 2)]
    fine = name.startswith(("libsoxr best", "libsoxr high", "SoX -m", "libsoxr medium"))
    if fine: u = np.arange(0, 1.0001, .0005); g = np.arange(-W, W + 1e-9, 1 / 64); hh = np.cos(np.pi * np.outer(g, u)) @ (np.interp(u, np.arange(0, 1.4, .0005), CURVES[name]) * np.r_[.5, np.ones(len(u) - 2), .5]) * .0005; t, h, sg = g, hh, 1.     # the first stage works at twice the rate; the later stages only fill in between
    for a in range(0, N, 20000):
        s = (np.arange(a, min(N, a + 20000)) - p0) / P; i = np.floor(s).astype(int)
        for k in range(-W + 1, W + 1): j = i + k; v = pad[np.clip(j + W, 0, len(pad) - 1)]; q = s - j; y = np.interp(q, t, h, 0, 0) if name != "each value held" else ((q >= -.5) & (q < .5)) * 1.; x[a:a + len(s)] += v * y * sg
    return x
def synth_curve(z, p0, P, N, W=90):
    """sound with the measured curve CURVES["measured"]"""
    u = np.arange(0, 1.4, .0005); t = np.arange(-W, W + 1e-9, 1 / 64); h = np.cos(np.pi * np.outer(t, u)) @ CURVES["measured"] * .0005 * np.cos(np.pi * t / 2 / W) ** 2; x = np.zeros(N); pad = np.r_[np.zeros(W), z, np.zeros(W + 2)]
    for a in range(0, N, 20000):
        s = (np.arange(a, min(N, a + 20000)) - p0) / P; i = np.floor(s).astype(int)
        for k in range(-W + 1, W + 1): x[a:a + len(s)] += pad[np.clip(i + k + W, 0, len(pad) - 1)] * np.interp(s - i - k, t, h, 0, 0)
    return x
