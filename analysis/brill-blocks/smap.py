"""Source places of the added sound S (left minus right, whitened).   PY smap.py WORK > smap.txt ; smap.tsv"""
from common import *; import map as mp; from scipy.signal import butter, sosfiltfilt, lfilter; from scipy.linalg import solve_toeplitz
def white(x, o):
    x = x - x.mean(); n = len(x); f = np.fft.rfft(x, 2 * n); r = np.fft.irfft(np.abs(f) ** 2)[:o + 1]; r[0] = r[0] * (1 + 1e-5) + 1e-6; return lfilter(np.r_[1, -solve_toeplitz(r[:o], r[1:])], [1], x)
F = np.fromfile(W + "lib.dll", "u1").astype(float); n = 3860; ms = np.load(W + "ms.npy"); G = np.concatenate([white(F[i:i + 65536], 32) for i in range(0, len(F) - 100, 65536)]); G = np.clip(G, -200, 200).astype("f4"); Gb = np.concatenate([white(F[i:i + 65536][::-1], 32)[::-1] for i in range(0, len(F) - 100, 65536)]); Gb = np.clip(Gb, -200, 200).astype("f4")
def bank(off, g):
    p = np.round(C0 + 5000 * P0 + (ms + off) * c).astype(int); D = g[np.clip(p[:, None] + 28 + np.arange(n)[None], 0, len(g) - 1)]; return D / np.sqrt(np.maximum((D ** 2).sum(1), n * 100.))[:, None]
D = sosfiltfilt(butter(6, 2250, "low", fs=R, output="sos"), np.array(A[:, 0], float) - np.array(A[:, 1], float)); ax = np.arange(len(D), dtype=float); Y = {}
for s in np.arange(-1, 1.01, .5):
    for d in (0, 1):
        # turned: the wave runs with the file's bytes falling, so the prediction is made in the order of time and laid on the file whitened in the same direction
        t = (np.arange(-60, n) + 28 + s) / 5000; M = np.zeros((NB, n), "f4")
        for k in range(NB):
            u = (P0 + k * B + (t if d == 0 else B - (n - 1 + 28 + s) / 5000 + np.arange(-60, n) / 5000)) * R; i = int(u[0]) - 2; j = int(u[-1]) + 3; v = np.interp(u, ax[i:j], D[i:j]); w = white(v, 48)[60:]; l = 4 * np.median(np.abs(w)) + 1e-6; w = np.clip(w, -l, l); w = w if d == 0 else w[::-1]; M[k] = w / np.sqrt(w @ w + 1e-9)
        Y[s, d] = M
def score(off):
    S = np.zeros((2, NB, len(ms)), "f4")
    for d, g in ((0, G), (1, Gb)):
        K = bank(off, g).T
        for (s, e), M in Y.items():
            if e == d: np.maximum(S[d], np.abs(M @ K), out=S[d])
    return S
def runs(E):
    V = np.minimum(E ** 2 * n / 2, 12) - 2.5; w = mp.way(V); o = []
    for k, q in enumerate(w):
        if q is None: continue
        l = (q[0], q[1], ms[q[2]] - k * (1 - 2 * q[1]))
        if o and o[-1][0] == l and o[-1][2] == k - 1: o[-1][2] = k; o[-1][3].append(E[q[0], q[1], k, q[2]])
        else: o.append([l, k, k, [E[q[0], q[1], k, q[2]]]])
    return o
f = open(H + "/smap.tsv", "w"); print("first last class dir source_first source_last likeness", file=f)
for nm, cl in (("grid of the right side", (0, .9104)), ("CONTROL, a third and two thirds later", (1 / 3, 2 / 3))):
    o = runs(np.stack([score(z) for z in cl])); good = [r for r in o if np.mean(r[3]) >= .04 and len(r[3]) >= 4]; print(f"{nm}: {len(o)} runs with {sum(len(r[3]) for r in o)} blocks; with a mean likeness of 0.04 or more {len(good)} runs with {sum(len(r[3]) for r in good)} blocks")
    for l, a, b, z in o:
        u = l[2] + a * (1 - 2 * l[1]) + cl[l[0]]; v = l[2] + b * (1 - 2 * l[1]) + cl[l[0]]
        if np.mean(z) >= .035: print(f"   {a}-{b} ({b - a + 1}) {'+-'[l[1]]} source {u:.2f} to {v:.2f}, sum {u + a if l[1] else a - u:.2f}, likeness {np.mean(z):.3f}")
        if nm[0] == "g": print(a, b, l[0], "+-"[l[1]], f"{u:.4f} {v:.4f} {np.mean(z):.4f}", file=f)
    sys.stdout.flush()
