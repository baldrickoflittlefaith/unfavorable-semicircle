"""Which file is the added sound S? As ssearch.py, but S and the file are whitened by linear prediction.   Every 8th block, one file.   PY sdense.py WORK jfx FILE > sdense.txt"""
from common import *; from scipy import fft; from scipy.signal import butter, sosfiltfilt, lfilter; from scipy.linalg import solve_toeplitz
def white(x, o=64):
    x = x - x.mean(); n = len(x); f = np.fft.rfft(x, 2 * n); r = np.fft.irfft(np.abs(f) ** 2)[:o + 1]; r[0] = r[0] * (1 + 1e-5) + 1e-6; return lfilter(np.r_[1, -solve_toeplitz(r[:o], r[1:])], [1], x)
D = sosfiltfilt(butter(6, 2250, "low", fs=R, output="sos"), np.array(A[:, 0], float) - np.array(A[:, 1], float)); T = int(3 * B * 5000) - 40; ax = np.arange(len(D)); P = []
for k in range(0, NB - 5, 8):
    for ph in (0, .5):
        v = np.diff(np.interp((P0 + k * B + (20 + ph + np.arange(T + 1)) / 5000) * R, ax, D)).astype("f4") if False else white(np.interp((P0 + k * B + (20 + ph + np.arange(T)) / 5000) * R, ax, D)).astype("f4"); lim = 4 * np.median(np.abs(v)) + 1e-6; v = np.clip(v, -lim, lim)
        for d in (1, -1): u = (v if d > 0 else np.clip(white(np.interp((P0 + k * B + (20 + ph + np.arange(T)) / 5000) * R, ax, D)[::-1]), -lim, lim)).astype("f4"); P.append((k, ph, d, u / np.sqrt(u @ u + 1e-9)))
BL = 1 << 18; Q = [np.conj(fft.rfft(p[3], BL)).astype('c8') for p in P]
def find(F):
    G = np.concatenate([white(F[i:i + 65536].astype(float), 32) for i in range(0, len(F) - 100, 65536)]).astype("f4"); c2 = np.r_[0, np.cumsum(G.astype("f8") ** 2)]; best = [(0., -1)] * len(P)
    for s in range(0, len(G) - T, BL - T):
        f = fft.rfft(G[s:s + BL], BL)
        for i, q in enumerate(Q):
            n = min(BL - T, len(G) - s - T)
            if n <= 0: continue
            r = fft.irfft(f * q, BL)[:n] / np.sqrt(np.maximum(c2[s + T:s + T + n] - c2[s:s + n], T * 100.)); j = int(r.argmax())
            if r[j] > best[i][0]: best[i] = float(r[j]), s + j
    return best
F = np.fromfile(sys.argv[3], "u1"); T64 = F[:len(F) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel(); b = find(F); t = find(T64[14000000:24000000]); lim = max(z for z, p in t); print(f"file with blocks of 64 turned: highest {lim:.3f}"); g = {}
for (k, ph, d, _), (z, p) in zip(P, b):
    if z > g.get(k, (0,))[0]: g[k] = (z, d, p, ph)
print("pieces above 1.2 x that:", sum(v[0] > 1.2 * lim for v in g.values()), "of", len(g))
for k, (z, d, p, ph) in sorted(g.items()):
    # source place in blocks: byte at the piece's first moment (forwards) or at its last (turned)
    m = (p - 20 - ph - C0 - 5000 * P0) / c if d > 0 else (p + T + 20 + ph - C0 - 5000 * P0) / c - 1
    print(k, "+-"[d < 0], f"{z:.3f} source {m:.3f} constant {m - k * d:.3f}", "***" if z > 1.2 * lim else "")
