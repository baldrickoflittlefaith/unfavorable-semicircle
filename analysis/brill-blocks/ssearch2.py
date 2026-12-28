"""Which file is the added sound S? As ssearch.py, but S and the file are whitened by linear prediction.   PY ssearch2.py WORK NAME FILE [NAME FILE ...] >> ssearch2.txt"""
from common import *; from scipy import fft; from scipy.signal import butter, sosfiltfilt, lfilter; from scipy.linalg import solve_toeplitz
def white(x, o=64):
    x = x - x.mean(); n = len(x); f = np.fft.rfft(x, 2 * n); r = np.fft.irfft(np.abs(f) ** 2)[:o + 1]; r[0] = r[0] * (1 + 1e-5) + 1e-6; return lfilter(np.r_[1, -solve_toeplitz(r[:o], r[1:])], [1], x)
D = sosfiltfilt(butter(6, 2250, "low", fs=R, output="sos"), np.array(A[:, 0], float) - np.array(A[:, 1], float)); T = int(3 * B * 5000) - 40; ax = np.arange(len(D)); P = []
for k in range(5, NB - 5, 40):
    for ph in (0, .5):
        v = np.diff(np.interp((P0 + k * B + (20 + ph + np.arange(T + 1)) / 5000) * R, ax, D)).astype("f4") if False else white(np.interp((P0 + k * B + (20 + ph + np.arange(T)) / 5000) * R, ax, D)).astype("f4"); lim = 4 * np.median(np.abs(v)) + 1e-6; v = np.clip(v, -lim, lim)
        for d in (1, -1): u = (v if d > 0 else np.clip(white(np.interp((P0 + k * B + (20 + ph + np.arange(T)) / 5000) * R, ax, D)[::-1]), -lim, lim)).astype("f4"); P.append((k, ph, d, u / np.sqrt(u @ u + 1e-9)))
BL = 1 << 18; Q = [np.conj(fft.rfft(p[3], BL)) for p in P]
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
a = sys.argv[2:]
for nm, fn in zip(a[::2], a[1::2]):
    F = np.fromfile(fn, "u1")
    for kind in ("plain", "64 turned"):
        if kind != "plain": F = F[:len(F) // 64 * 64].reshape(-1, 64)[:, ::-1].ravel()
        b = find(F); L = []
        for (k, ph, d, _), (z, p) in zip(P, b): L.append((d, p - d * (5000 * k * B) , k, z, p))
        L.sort(); print(nm, kind, len(F), "bytes; best single:", *[f"{z:.2f}@{k}" for d, c_, k, z, p in sorted(L, key=lambda q: -q[3])[:6]]); i = 0
        while i < len(L):
            j = i
            while j + 1 < len(L) and L[j + 1][0] == L[i][0] and L[j + 1][1] - L[i][1] <= 3: j += 1
            g = {q[2]: q[3] for q in L[i:j + 1]}
            if len(g) >= 2: print("    line", "forwards" if L[i][0] > 0 else "turned", f"constant {L[i][1]:.0f}:", " ".join(f"{k}:{z:.2f}" for k, z in sorted(g.items())))
            i = j + 1
        sys.stdout.flush()
