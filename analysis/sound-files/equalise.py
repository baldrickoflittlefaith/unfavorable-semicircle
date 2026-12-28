"""Decision-directed equaliser. No knowledge of what the bytes should say: round, fit the smearing h (value = h * bytes + c),
take what it does not explain back onto the bytes, round again. Any byte 0..255 may come out."""
import numpy as np
from scipy.signal import fftconvolve
def fit(v, b, K, sel):
    n = 2 * K + 1; f = b.astype("f8") - 128; A = np.zeros((n + 1, n + 1)); y = np.zeros(n + 1)
    for i in range(0, len(sel), 100000):
        s = sel[i:i + 100000]; s = s[(s >= K) & (s < len(v) - K)]
        M = np.ones((len(s), n + 1))
        for j in range(-K, K + 1): M[:, j + K] = f[s - j]
        A += M.T @ M; y += M.T @ (v[s] - 128.)
    h = np.linalg.solve(A + 1e-3 * np.eye(n + 1), y); return h[:n], h[n]
def equalise(v, passes=8, K=24, verbose=True, start=None):
    b = np.clip(np.round(v), 0, 255) if start is None else start.astype("f8")
    rng = np.random.default_rng(1); sel = np.sort(rng.choice(len(v), min(len(v), 600000), replace=False))
    for it in range(passes):
        h, c = fit(v, b, K, sel)
        r = v - 128. - c - fftconvolve(b - 128., h, "same")
        nb = np.clip(np.round(b + r * (.8 / max(h[K], .5))), 0, 255)
        ch = (nb != b).mean(); b = nb
        if verbose: print("pass %d: h0 %.3f h1 %.3f c %.3f left over sd %.3f, bytes changed %.5f" % (it, h[K], h[K + 1], c, r.std(), ch), flush=True)
        if ch < 2e-5: break
    h, c = fit(v, b, K, sel); r = v - 128. - c - fftconvolve(b - 128., h, "same")
    return b.astype("u1"), r, h
def wiggle(so, v, allowed, move=.3):
    """see wiggle.c. returns (bytes, a, left over)"""
    import ctypes
    L = ctypes.CDLL(so); v = np.ascontiguousarray(v, dtype="f4"); al = np.zeros(256, "u1"); al[list(allowed)] = 1
    out = np.zeros(len(v), "u1"); amp = np.zeros(len(v), "f4")
    L.wiggle(v.ctypes.data_as(ctypes.c_void_p), ctypes.c_long(len(v)), al.ctypes.data_as(ctypes.c_void_p), ctypes.c_float(move), out.ctypes.data_as(ctypes.c_void_p), amp.ctypes.data_as(ctypes.c_void_p))
    return out, amp, v - amp * (1 - 2. * (np.arange(len(v)) & 1)) - out
