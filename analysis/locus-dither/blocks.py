"""blocks.py SODIR VDIR DLL N FIRST COUNT [sim PERIOD PHASE]: test 5 of CHECKS.txt. At every value: log likelihood of the next 16 heights with an empty filter memory, less that along the path found. The scores, clipped to -10 and 5, are folded on all periods from 1,000 to 500,000 (at least 3 blocks).
sim: OUR simulated noise with the memory emptied at that period."""
import sys, ctypes, numpy as np
from readnoise import soundtrack, L, NS; from filters import loglik, follow; from candidates import sim; from state import LIP, vp
def score(d, X, b, W=16):
    g = ctypes.CDLL(d + "/blocks.so").scan; g.restype = None; g.argtypes = [vp, ctypes.c_int, ctypes.c_int, vp, vp, ctypes.c_long, ctypes.c_int, vp, vp]; o = np.zeros(len(b), "f4")
    for s in range(0, len(b), 200000):
        a = max(0, s - 500); z = min(len(b), s + 200000 + 100); lk = loglik(X[a:z], b[a:z]); _, n, f, _ = follow(d + "/path.so", LIP, lk); T = len(lk); u, v = np.zeros(T, "f4"), np.zeros(T, "f4"); g(lk.ctypes.data, lk.shape[1], int(NS[0]), f.ctypes.data, n.ctypes.data, T, W, u.ctypes.data, v.ctypes.data); o[s:z] = (u - v)[s - a:]
    return o
if __name__ == "__main__":
    d, V, dll, N, a, m = sys.argv[1:7]; N, a, m = int(N), int(a), int(m); X, b = soundtrack(V, dll, N, a, a + m)
    if sys.argv[7:]:
        p, q = int(sys.argv[8]), int(sys.argv[9]); z = np.zeros(p - q, "i4"); t = np.r_[z, sim(d + "/shape.so", LIP, [], 2, m, reset=p, seed=4)][p - q:][:m]; t = np.r_[sim(d + "/shape.so", LIP, [], 2, m + p, reset=p, seed=4)][p - q:p - q + m]; v = np.maximum((b.astype(int) - 128) * 256 + t, -32768); X = np.c_[L[v & 255], -L[(v >> 8) & 255]] + np.random.default_rng(3).normal(0, 1, (m, 2)) * [.3, .42]
    o = np.clip(score(d, X, b), -40, 12); np.save(f"{d}/reset{N}.npy", o); k = np.argsort(-o)[:6]; print(f"LOCUS {N}, {m} bytes from {a}: median {np.median(o):.1f}; highest", [(int(i) + a, round(float(o[i]), 1)) for i in k], flush=True)
    if sys.argv[7:]: print("OUR SIMULATION, scores at the emptied places:", np.round(o[q::p], 1))
    o = np.clip(o, -10, 5).astype("f4"); P1 = min(500000, m // 3); B = np.zeros(P1 - 999, "f4"); F = np.zeros(P1 - 999, "i4"); g = ctypes.CDLL(d + "/blocks.so").fold; g.restype = None; g.argtypes = [vp, ctypes.c_long, ctypes.c_int, ctypes.c_int, vp, vp]; g(o.ctypes.data, m, 1000, P1, B.ctypes.data, F.ctypes.data)
    z = (B - o.mean()) * (m // np.arange(1000, P1 + 1)) ** .5 / o.std(); k = np.argsort(-z)[:5]; print("best periods (period, first place, blocks, mean score, lead in standard errors):", [(int(i) + 1000, int(F[i]) + a, m // (int(i) + 1000), round(float(B[i]), 2), round(float(z[i]), 1)) for i in k])
    if P1 >= 220500: i = 219500; print("period 220,500 (Audacity's export):", int(F[i]) + a, round(float(B[i]), 2), round(float(z[i]), 1), "| middle of all periods", round(float(np.median(z)), 1))
