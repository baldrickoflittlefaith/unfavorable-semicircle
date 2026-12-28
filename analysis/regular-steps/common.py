"""Shared: the sounds, the comb at sample precision, and events without frames. PCM = folder of raw decoded sounds made by run.sh."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/../numbered-files"]; os.environ.setdefault("NUMBA_CACHE_DIR", sys.argv[1])
import lib; from scipy.linalg import solve_toeplitz; from scipy.ndimage import maximum_filter1d
W = sys.argv[1] + "/"; R = 44100
# name, file, channels, side, seconds cut off at the start and length (stretch as in joins.tsv), flagged signs, distance, stretches x signs searched
PLACES = [("BROTHER 3 L", "b3", 2, 0, 0, None, ("level",), 5.5784, 8), ("BROTHER 3 R", "b3", 2, 1, 0, None, ("click", "level", "spectrum"), 5.5784, 8),
          ("BROTHER 23 L", "b23", 2, 0, 0, None, ("level",), 5.5784, 8), ("BROTHER 23 R", "b23", 2, 1, 0, None, ("level", "spectrum"), 5.5784, 8),
          ("BROTHER 9 R", "b9", 2, 1, 0, None, ("level",), 5.5784, 8), ("BROTHER 30 R", "b30", 2, 1, 0, None, ("level",), 5.5784, 8),
          ("BRILL 49999 L", "brill", 2, 0, 0, None, ("click",), 3.9166, 8), ("HARVEST 13,500 s", "h1", 1, 0, 30, 1500, ("click",), 1.0531, 96), ("HARVEST 21,000 s", "h2", 1, 0, 30, 1500, ("level",), 1.9404, 96)]
def sound(f, ch, side): return np.array(np.memmap(W + f + ".f32", "<f4", "r").reshape(-1, ch)[:, side])
def comb(t, T, lo=1, hi=60):
    """as in the first search (two neighbouring pieces of 10 ms), but the times t are at sample precision; lengths and phases in seconds"""
    L = lib.lengths(T * 100, lo * 100, hi * 100); c, p = lib.fold(np.sort(t) * 100, L); return L / 100, lib.tail(c, np.ceil(T * 100 / L), min(1, 2 * len(t) / (T * 100))), c, p / 100 + .01
def peaks(v, n, gap=2205):
    """the n highest local maxima, none within gap samples of a higher one"""
    p = np.flatnonzero((v >= maximum_filter1d(v, 2 * gap + 1)) & (v > 0)); return p[np.argsort(-v[p], kind="stable")[:n]]
def events(x, kind, share=.003):
    """clicks or steps of level at every sample; ranked in pieces of 30 s as in the first search; times in seconds"""
    out = []; P = 30 * R; m = R // 2
    for a in range(0, len(x), P):
        lo = max(0, a - m); y = x[lo:a + P + m].astype(float); y = y - y.mean(); n = len(y); k = round(min(P, len(x) - a) / 441 * share)
        if n < R or k < 1 or np.sqrt((y * y).mean()) < 1e-4: continue
        w = 2205; c = np.r_[np.zeros(w + 1), np.cumsum(y * y)]; c = np.r_[c, np.full(w, c[-1])]; back = c[w:w + n] - c[:n]; fore = c[2 * w:2 * w + n] - c[w:w + n]
        on = (back + fore) / (2 * w) > 1e-6
        if kind == "level": v = np.abs(np.log((np.sqrt(np.maximum(fore, 0) / w) + 1e-6) / (np.sqrt(np.maximum(back, 0) / w) + 1e-6)))
        else:
            F = np.fft.rfft(y, 1 << int(np.ceil(np.log2(2 * n)))); ac = np.fft.irfft(np.abs(F) ** 2)[:33]; ac[0] *= 1 + 1e-6
            r = lib.residual(y.astype("f4"), solve_toeplitz(ac[:32], ac[1:]).astype("f4")).astype(float); q = np.r_[np.zeros(w + 1), np.cumsum(r)]; q = np.r_[q, np.full(w, q[-1])]; v = r / ((q[2 * w:2 * w + n] - q[:n]) / (2 * w) + 1e-7)
        v = np.where(on, v, 0.); v[:w] = 0; v[-w:] = 0; v[:a - lo] = 0; v[a - lo + P:] = 0; p = peaks(v, k); out.append((p + lo) / R)
    return np.sort(np.concatenate(out))
