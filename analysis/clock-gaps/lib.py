"""Shared code: clocks, the six rules, the score. Run from the project folder; ST_TMP = an empty work folder"""
import sys; sys.path.insert(0, 'analysis/straighten')
from st import *
import re, scipy.fft as sf
SEASONS = ('4', '5', '6', '7b', '9', '10', '16', '17'); RULES = 'ABCDEF'; W = np.arange(20, 216); LAG = np.arange(40, 201)
def clock(s):
    x, t, _ = season(s); k = np.minimum(t[:, 0], t[:, 1] - back(s)).astype(float); assert (np.diff(k) >= 0).all(); return x.astype(float), k
def usual(d): v = np.lib.stride_tricks.sliding_window_view(np.pad(d, 100, 'reflect'), 201); return np.maximum(np.median(v, 1), 1)
def rule(t, r):
    """times alone -> number of lost videos just before each video"""
    d = np.diff(t); p = usual(d); stop = d > 10 * p; e = d - p; R = lambda v: np.floor(v + .5)
    if r == 'A': k = R(d / p) - 1
    if r == 'B': k = R((d / p - 1) / .57)
    if r == 'C': k = (d >= 1.5 * p) & (d <= 2.5 * p)
    if r in 'DE': k = R(e / 12)
    if r == 'E': k = np.minimum(k, 1)
    if r == 'F':
        y = np.r_[0, np.cumsum(np.where(stop, 0, e))]; m = np.median(np.lib.stride_tricks.sliding_window_view(y, 3), 1); s = np.zeros(len(d)); s[2:len(d) - 2] = m[3:] - m[:-3]    # pause i lies between videos i and i+1: i-2..i before, i+1..i+3 after
        top = np.lib.stride_tricks.sliding_window_view(np.pad(s, 2, constant_values=-9e9), 5).max(1); first = np.r_[True, s[1:] != s[:-1]]; k = np.where((s == top) & first, R(s / 12), 0)
    k = np.maximum(np.asarray(k, float), 0).astype(int); k[stop] = 0; return np.r_[0, k]
def flat(x): k = np.ones(401) / 401; y = x - np.stack([np.convolve(np.pad(x[:, c], 200, 'edge'), k, 'valid') for c in range(3)], 1); return y / np.sqrt((y * y).sum(1).mean())
def like(y, gaps):
    p = np.arange(len(y)) + np.cumsum(gaps); N = sf.next_fast_len(int(p[-1]) + 217, True); g = np.zeros((4, N), np.float32); g[:3, p] = y.T; g[3, p] = 1
    F = sf.rfft(g, axis=1); a = sf.irfft(F.real ** 2 + F.imag ** 2, N, axis=1)[:, W].astype(float); return a[:3].sum(0) / np.maximum(a[3], 1)
def peak(a): c = np.r_[0, np.cumsum(a)]; i = LAG - 20; return (c[i + 3] - c[i - 2]) / 5 - (c[i - 7] - c[i - 15] + c[i + 16] - c[i + 8]) / 16
def score(y, gaps): v = peak(like(y, gaps)); j = int(v.argmax()); return float(v[j]), int(LAG[j])
def slid(k, r): return np.r_[0, np.roll(k[1:], int(r.integers(50, len(k) - 50)))]
def swapped(k, r, b=300): return np.r_[0, k[1:][np.lexsort((r.random(len(k) - 1), np.arange(len(k) - 1) // b))]]
def near(n, r, b=25): return np.argsort(np.arange(n) + r.uniform(0, b, n))
