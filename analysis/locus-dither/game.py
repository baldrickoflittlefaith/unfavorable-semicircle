"""game.py SODIR VDIR N SAMPLE0 K ...: LOCUS 2, 14 and 6, whose input is not known. SAMPLE0 = which sample of the WAV file the first high byte of the soundtrack is; block starts number K are searched there, from the low bytes alone. The input is the byte nearest to the high byte's height (needed only for the size of the rounding steps)."""
import sys, numpy as np, scipy.fft as sf
from readnoise import NS, L, LOW; from blockstate import setup, searchblock, block; sys.path.insert(0, sys.path[0] + "/../locus-values"); from decode import load, parity; from tofile import piece
PN = np.exp(-.5 * (NS / 2.03) ** 2); PN /= PN.sum(); LN = L[NS & 255]   # shares of n under the filter found
def refine(x, y, cut=.032, it=10, s0=1.2, s1=.4):
    """x = heights from tofile.piece, y = the sound: the missing band again, now with the true shares of n and the heights' own frequencies, byte 0 clipped"""
    n = len(y); F = sf.rfft(y); free = np.arange(len(F)) / n < cut; H = np.full(256, 1 / 256)
    for i in range(it):
        s = s0 * (s1 / s0) ** (i / (it - 1)); e = np.empty(n); w = H * np.exp(-.5 * ((x[1::2, None] - L) / (s + .1)) ** 2) + 1e-200; w /= w.sum(1, keepdims=True); e[1::2] = w @ L; H = w.mean(0) + 1e-4; H /= H.sum(); z = w[:, 0]   # z: chance that the byte is 0
        k = np.exp(-.5 * ((x[::2, None] - LN) / s) ** 2) + 1e-9; q0 = PN * (NS <= 0); u = k * PN * (1 - z[:, None]); v = np.exp(-.5 * ((x[::2] - L[0]) / s) ** 2) * q0.sum() * z; a = u + k * PN * (NS > 0) * z[:, None]; t = a.sum(1) + v; e[::2] = (a @ LN + v * L[0]) / t
        Y = sf.rfft(e); Y[~free] = F[~free]; x = sf.irfft(Y, n)
    return x
def heights(V, N, a, m):
    """low and high heights from pair a on; pair 0 holds the first high byte"""
    low = parity(V, f"LOCUS{N}"); st = 14 + (low + 15) % 2; s = max(0, a - 2048); y = load(V, f"LOCUS{N}", low, st - 1 + 2 * s, st - 1 + 2 * (s + 8192)); return refine(piece(y)[0], y).reshape(-1, 2)[a - s:a - s + m], st
if __name__ == "__main__":
    d, V, N, s0 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); g = setup(d)
    for k in map(int, sys.argv[5:]):
        a = k * 220500 - s0; X, st = heights(V, N, a, 3000); b = np.abs(X[:, 1:] - L).argmin(1).astype("u1"); lk = -.5 * ((X[:, :1] - LOW[b]) / .35) ** 2; lk = np.logaddexp(lk, np.log(.002)).astype("f4"); lk -= lk.max(1, keepdims=True); s, m = searchblock(g, 0, b, lk); D = g.draws(1, int(s[0])); print(f"LOCUS {N}, first high byte at value {st}; block {k} at pair {a}: best state {s[0]} followed {m[0]} values, second {m[1]}; draws since start 1: {D:,}; less 2 x sample: {(D - 2 * 220500 * k) % 2**31:,}", flush=True)
