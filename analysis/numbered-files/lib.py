"""Shared by the scripts of this folder: decoding, the four signs of a join, the fold over block lengths, and the order of names sorted as text."""
import subprocess, numpy as np
from numba import njit
from scipy.linalg import solve_toeplitz
from scipy.special import betainc, gammaincc
from scipy.ndimage import maximum_filter1d
HOP = .01
def decode(path, ch, sec=30, limit=None):
    """yields float32 arrays samples x channels, at the rate of the file"""
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", path, "-map", "0:a:0", "-f", "f32le", "-"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
    return p.stdout, p
@njit(fastmath=True, cache=True)
def residual(x, a):
    n, m = len(x), len(a); out = np.zeros(n, np.float32)
    for i in range(m, n):
        s = x[i]
        for j in range(m): s -= a[j] * x[i - 1 - j]
        out[i] = abs(s)
    return out
def rank(v):
    """share of the values that are at least as high, by order"""
    o = np.argsort(-v, kind="stable"); r = np.empty(len(v)); r[o] = (np.arange(len(v)) + 1) / len(v); return r
def signs(x, sr):
    """x: one channel, at most about 30 s plus nothing. Returns ranks (4 x frames of 10 ms; 1 = unremarkable) and band levels (frames of 0.25 s x 25), sound yes/no per frame"""
    h = sr / 100; n = int(len(x) / h); e = (np.arange(n + 1) * h).astype(int); y = x - x.mean()
    R = np.ones((4, n), np.float32); nb = n // 25
    if n < 100 or np.sqrt((y ** 2).mean()) < 1e-4: return R, np.full((nb, 25), np.nan, np.float32), np.zeros(n, bool)
    F = np.fft.rfft(y, 1 << int(np.ceil(np.log2(2 * len(y))))); ac = np.fft.irfft(np.abs(F) ** 2)[:33]; ac[0] *= 1 + 1e-6
    r = residual(y.astype(np.float32), solve_toeplitz(ac[:32], ac[1:]).astype(np.float32)); pk = np.maximum.reduceat(r, e[:-1])
    c = np.concatenate([[0], np.cumsum(y.astype(float) ** 2)]); cr = np.concatenate([[0], np.cumsum(r.astype(float))])
    lev = lambda a, b: np.sqrt((c[np.clip(b, 0, len(y))] - c[np.clip(a, 0, len(y))]) / np.maximum(np.clip(b, 0, len(y)) - np.clip(a, 0, len(y)), 1)) + 1e-6
    m = (e[:-1] + e[1:]) // 2; w = int(.05 * sr); near = (cr[np.clip(m + w, 0, len(y))] - cr[np.clip(m - w, 0, len(y))]) / (np.clip(m + w, 0, len(y)) - np.clip(m - w, 0, len(y))) + 1e-7
    on = lev(m - w, m + w) > 1e-3; click = pk / near; step = np.abs(np.log(lev(m, m + w) / lev(m - w, m)))
    k = 2048; st = np.clip(m - k // 2, 0, len(y) - k); win = np.hanning(k); S = np.empty((n, 24), np.float32); edges = np.unique(np.geomspace(1, min(16000 * k / sr, k // 2), 25).astype(int)); fr = np.linspace(1, 400 ** 1, 1)
    ed = np.maximum.accumulate(np.round(1 + (np.geomspace(1, 400, 25) - 1) * (min(16000, sr / 2 - 100) * k / sr - 1) / 399 + np.arange(25) * .5).astype(int)); ed = np.maximum(ed, np.arange(25) + 1)
    for a in range(0, n, 500):
        P = np.abs(np.fft.rfft(y[st[a:a + 500, None] + np.arange(k)] * win, axis=1)) ** 2; S[a:a + 500] = np.log10(np.add.reduceat(P, ed, axis=1)[:, :24] / np.maximum(np.diff(ed), 1) + 1e-7)
    A = (S[np.clip(np.arange(n) - 3, 0, n - 1)] + S[np.clip(np.arange(n) - 6, 0, n - 1)]) / 2; B = (S[np.clip(np.arange(n) + 3, 0, n - 1)] + S[np.clip(np.arange(n) + 6, 0, n - 1)]) / 2; spec = np.abs(A - B).mean(1)
    q = int(.002 * sr); g = np.stack([lev(e[:-1] + i * q, e[:-1] + (i + 1) * q) for i in range(5)]).min(0); W = int(.25 * sr); gap = lev(m - W, m + W) / g
    for i, v in enumerate((click, step, spec, gap)):
        v = np.where(on | (i == 3), v, 0.); v[:2] = v[-2:] = 0; v = np.where(v >= maximum_filter1d(v, 11), v, 0.) + 1e-9 * np.arange(n) / n; R[i] = rank(v)
    band = np.concatenate([S, 2 * np.log10(lev(m - w, m + w))[:, None]], 1)[:nb * 25].reshape(nb, 25, 25).mean(1); band[~on[:nb * 25].reshape(nb, 25).any(1)] = np.nan
    return R, band.astype(np.float32), on
def piecewise(read, sr):
    """signs of a whole channel read by read(number of samples), 30 s at a time, each time with half a second of the sound before and after, so that the edges of our own pieces leave no mark"""
    m = sr // 2; before = np.zeros(0, np.float32); now = read(30 * sr)
    while len(now):
        after = read(30 * sr); x = np.concatenate([before[-m:], now, after[:m]]); a = 50 if len(before) else 0; q = signs(x, sr); n = min(3000, q[0].shape[1] - a) if len(now) == 30 * sr else q[0].shape[1] - a
        R = q[0][:, a:a + n]; R = np.stack([rank(-r) for r in R]).astype(np.float32); yield R, q[2][a:a + n]
        before, now = now, after
def track(x, sr):
    p = [0]
    def read(n): v = x[p[0]:p[0] + n]; p[0] += n; return v
    return np.concatenate([q[0] for q in piecewise(read, sr)], 1)
@njit(cache=True)
def fold(t, L):
    """t: event times (frames of 10 ms); for each length L (frames) the highest number of events in two neighbouring bins, and that phase"""
    n = len(t); C = np.zeros(int(L.max()) + 3, np.int32); best = np.zeros(len(L), np.int32); ph = np.zeros(len(L), np.int32); B = np.zeros(n, np.int32)
    for i in range(len(L)):
        l = L[i]; v = 1. / l
        for j in range(n): x = t[j] * v; B[j] = max(0, int((x - np.floor(x)) * l + 1e-7))
        for j in range(n): C[B[j]] += 1
        for j in range(n):
            c = C[B[j]] + C[B[j] + 1]
            if c > best[i]: best[i] = c; ph[i] = B[j]
        for j in range(n): C[B[j]] = 0
    return best, ph
def tail(c, K, q): c = np.minimum(c, K); return -np.log10(np.maximum(np.where(c > 0, betainc(np.maximum(c, 1), K - c + 1, q), 1), 1e-300))
def lengths(T, lo, hi): return np.exp(np.arange(np.log(lo), np.log(min(hi, T / 5)), 1. / T)) if T / 5 > lo else np.zeros(0)
def comb(R, share, lo, hi):
    """best block length for one sign in one stretch: score, length s, phase s, events, blocks, list of best 5 separate lengths"""
    t = np.flatnonzero(R <= share).astype(float); T = len(R); L = lengths(T, lo * 100, hi * 100)
    if len(t) < 5 or not len(L): return None
    c, p = fold(t, L); K = np.ceil(T / L); s = tail(c, K, min(1, 2 * len(t) / T)); return t, L, c, p, K, s
def textorder(n, first): return np.array(sorted(range(first, first + n), key=str)) - first   # place in the sound -> number of the file
def gamma_tail(score, m): return -np.log10(max(gammaincc(m, score), 1e-300))
