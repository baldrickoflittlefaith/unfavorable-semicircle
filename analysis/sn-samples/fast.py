"""The same comparison as engine.score, but in blocks and with the library kept at fixed rates, so it runs many times faster."""
from engine import *
np.seterr(all="ignore"); STEP = 1.12
class Lib:
    def __init__(s, y, sr, lim): s.sr, s.lim, s.w, s.spec, s.T = sr, lim, {}, (None, None), Track(y, sr)
    def wave(s, i):
        """The library at rate 300 x 1.12^i (nearly)."""
        if i not in s.w:
            B = s.T; m = next_fast_len(int(300 * STEP ** i / B.sr * B.n), real=True); m += m & 1; m = min(m, B.n // 2 * 2); X = np.zeros(m // 2 + 1, np.complex64); k = min(len(B.X), m // 2); X[:k] = B.X[:k]; s.w[i] = (irfft(X, m)[:int(B.len / B.sr * B.sr * m / B.n)], B.sr * m / B.n)
        return s.w[i]
    def blocks(s, i, n, L):
        key = (i, n, L)
        if s.spec[0] != key:
            y, r = s.wave(i); hop = n - 2 * L; nb = max(1, -(-len(y) // hop)); z = np.zeros(nb * hop + 2 * L, np.float32); z[L:L + len(y)] = y; s.spec = (key, rfft(np.lib.stride_tricks.sliding_window_view(z, n)[::hop], axis=1), float((y.astype(float) ** 2).mean()))
        return s.spec
def score_fast(T, q, fA, lib):
    """Best score and its place (s). T from engine.template."""
    f = fA / q; i = max(0, int(np.ceil(np.log(2.4 * f / 300) / np.log(STEP)))); y, rate = lib.wave(i); p = slow(T, q, rate); L = len(p); LL = -(-L // 64) * 64; n = 1 << int(np.ceil(np.log2(6 * LL))); K = int(f / rate * n); P = rfft(p.astype(np.float32), n)[:K]
    w = max(3, int(.03 * K)); e = np.abs(P) ** 2; c = np.cumsum(np.r_[0, e]); a = np.arange(K); u, v = np.maximum(0, a - w), np.minimum(K, a + w + 1); g = (c[v] - c[u]) / (v - u); G = 1 / np.sqrt(g + 1e-3 * g.max()); G[:max(1, int(.02 * K))] = 0
    Z = np.zeros(n // 2 + 1, np.complex64); Z[:K] = P * G; pp = irfft(Z, n)[:L]; H_ = np.conj(rfft(pp, n)[:K]); _, S, ms = lib.blocks(i, n, LL); hop = n - 2 * LL; Y = np.zeros((len(S), n // 2 + 1), np.complex64); Y[:, :K] = S[:, :K] * G; yy = irfft(Y, axis=1); Y[:, :K] *= H_; cc = irfft(Y, axis=1)[:, LL:LL + hop]
    cs = np.cumsum(yy.astype(np.float64) ** 2, axis=1); v = cs[:, LL + L - 1:LL + L - 1 + hop] - cs[:, LL - 1:LL - 1 + hop]; r = cc / np.sqrt(np.maximum(v, 1e-4 * L * cs[:, -1].mean() / n) * float(pp.astype(float) @ pp)); j = int(r.argmax()); b, k = divmod(j, hop); return float(r[b, k]), (b * hop + k) / rate
