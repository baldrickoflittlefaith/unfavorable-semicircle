"""Slow a sound q times (q >= 1) and lay it over a whole soundtrack, as a wave. Both ways round are covered by swapping the two sounds."""
from lib import *
from scipy.fft import rfft, irfft, next_fast_len
RT2 = 1.25
def band(x, sr, f, out):
    """x (rate sr) low-passed at f and brought to rate out (exactly, by cutting its spectrum)."""
    n = next_fast_len(len(x) + 2 * sr // 10); X = rfft(np.asarray(x, np.float32), n); m = int(round(n * out / sr)); m += m & 1; Y = np.zeros(m // 2 + 1, np.complex64); k = min(int(f / sr * n), m // 2, len(X) - 1); Y[:k] = X[:k]
    return irfft(Y, m) * (m / n), sr * m / n                       # new wave and its true rate
class Track:
    """A soundtrack (one side) kept as its spectrum, so any band can be read off quickly."""
    def __init__(s, x, sr):
        s.sr = sr; s.len = len(x); s.n = next_fast_len(len(x) + sr); s.X = rfft(np.asarray(x, np.float32) / 32000, s.n)
        s.cache = {}
    def at(s, f):
        """Spectrum below f, on a fast length m; rate = sr*m/n."""
        m = next_fast_len(int(np.ceil(2 * RT2 * f / s.sr * s.n)), real=True); m += m & 1; m = min(m, s.n // 2 * 2); return m
def template(x, sr, t, d, fA):
    """d seconds from t, low-passed at fA, at rate about 8 x fA for exact reading between samples."""
    a = max(0, int((t - .05) * sr)); y = np.asarray(x[a:int((t + d + .05) * sr)], np.float64) / 32000; n = len(y); up = max(1, int(np.ceil(8 * fA / sr))); Y = np.fft.rfft(y * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (.02 * sr))); f = np.fft.rfftfreq(n, 1 / sr); Y[f > fA] = 0
    z = np.fft.irfft(Y, n * up) * up; r = sr * up; o = int((t - a / sr) * r); return z, r, o, int(d * r)
def slow(T, q, rate):
    z, r, o, l = T; n = int(l / r * q * rate); return np.interp(o + np.arange(n) / rate / q * r, np.arange(len(z)), z)
def score(T, q, fA, B, eq=True, rev=False, wave=False):
    """Correlation at every place of B (rate returned). eq: flatten both by the first sound's own smoothed spectrum."""
    f = fA / q; m = B.at(f); rate = B.sr * m / B.n; p = slow(T, q, rate); p = p[::-1] if rev else p; L = len(p); K = int(f / B.sr * B.n); lo = max(1, int(.02 * K)); P = rfft(p.astype(np.float32), m)[:K]
    if eq:
        w = max(3, int(.03 * K)); e = np.abs(P) ** 2; c = np.cumsum(np.r_[0, e]); i = np.arange(K); a, b = np.maximum(0, i - w), np.minimum(K, i + w + 1); g = (c[b] - c[a]) / (b - a); G = 1 / np.sqrt(g + 1e-3 * g.max())
    else: G = np.ones(K, np.float32)
    G[:lo] = 0; Z = np.zeros(m // 2 + 1, np.complex64); Z[:K] = P * G; pp = irfft(Z, m)[:L]                # the part inside the sound's own length
    H_ = rfft(pp, m)[:K]; Z[:K] = B.X[:K] * G; y = irfft(Z, m); Z[:K] *= np.conj(H_); c = irfft(Z, m)[:max(1, int(B.len / B.sr * rate) - L)]
    s = np.cumsum(np.r_[0., y.astype(float) ** 2]); v = s[L:L + len(c)] - s[:len(c)]; fl = 1e-4 * s[-1] / m * L; r = c / np.sqrt(np.maximum(v, fl) * float(pp.astype(float) @ pp))
    return (r, rate) if not wave else (r, rate, pp, y)
def cut(x, sr, a, b):
    """A stretch of a soundtrack as a Track. Its times count from a."""
    return Track(x[int(a * sr):int(b * sr)], sr)
def scan(T, fA, B, qs, **k):
    out = np.zeros((len(qs), 2))
    for i, q in enumerate(qs):
        r, rate = score(T, q, fA, B, **k); j = int(r.argmax()); out[i] = r[j], j / rate
    return out
def grid(lo, hi, step): return np.exp(np.arange(np.log(lo), np.log(hi) + step, step))
