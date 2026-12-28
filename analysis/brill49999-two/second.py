"""second.py WORK OLDWORK LIBRARY.dll : part 2c of CHECKS.txt. Second file of BRILL 49999, error on the constant places of its rows of 68, filter learnt on even rows, tested on odd ones; before and after the library jfxwebkit.dll is taken off."""
import sys, os, numpy as np
W, OLD, LIB = sys.argv[1:4]; os.environ["B49999"] = OLD; os.environ.setdefault("W", "10"); sys.argv = ["x"]; sys.dont_write_bytecode = True; sys.path.insert(0, "../brill49999-signal")
WK = W
from sym import *; import est
F = np.fromfile(LIB, "u1").astype(float); C0 = 16362787; f = int(np.load(OLD + "/first.npy")) - 5.25
LEV = []
def held(d, n): # held bytes at 44,100, each sample the mean over its own time; d = shift in bytes
    c = np.r_[0, np.cumsum(F[C0 - 10:C0 + 5000 * 152] - 128)]; p = (np.arange(n + 1) / sr) * 5000 + 10 + d; i = np.floor(p).astype(int); return np.diff(c[i] + (p - i) * (c[i + 1] - c[i])) * sr / 5000
def takeoff(x, n1=int(150 * sr)):
    x = x[:n1]; K = 60; u = np.pad(held(0, n1), K); B = sr; out = x.copy(); drop = []; LEV.clear(); nb = n1 // B; GG = []; gg = []; xx = []
    for b in range(nb):
        A = np.lib.stride_tricks.sliding_window_view(u, 2 * K + 1)[b * B:(b + 1) * B] ; A = np.c_[A, np.ones(B)]; y = x[b * B:(b + 1) * B]; GG.append(A.T @ A); gg.append(A.T @ y); xx.append(y.var())
    for b in range(nb):
        L = [k for k in range(max(0, b - 30), min(nb, b + 31)) if abs(k - b) > 1]; w_ = 1 / np.array([xx[k] for k in L]); G = sum(v * GG[k] for v, k in zip(w_, L)); r = sum(v * gg[k] for v, k in zip(w_, L)); m = 2 * K + 1; G[:m, :m] += np.eye(m) * np.trace(G[:m, :m]) / m * 1e-3; h = np.linalg.solve(G, r)
        A = np.lib.stride_tricks.sliding_window_view(u, 2 * K + 1)[b * B:(b + 1) * B]; p = A @ h[:-1]; y = x[b * B:(b + 1) * B]; q = p - p.mean(); lev = float(q @ y / (q @ q + 1e-9)); LEV.append(lev); p = lev * q; out[b * B:(b + 1) * B] = y - p; drop.append(1 - (y - p).var() / y.var())
    return out, np.array(drop)
def test(x):
    est.x = x; r = np.arange(100, 520); c = np.array(list(KN)); T = (f + 68 * r[:, None] + c[None]).astype(float); X = sfeat(T.ravel()); X = np.c_[X, np.ones(len(X))]; y = np.tile(np.array([KN[k] for k in c]), len(r)); od = np.repeat(r % 2 == 1, len(c)); hi = y > 0
    A = X[~od]; G = A.T @ A; G[:-1, :-1] += np.eye(len(G) - 1) * len(A) * .03 ** 2; h = np.linalg.solve(G, A.T @ y[~od]); e = X[od] @ h - y[od]; q = hi[od]; return np.sqrt((e ** 2).mean()), np.sqrt((e[~q] ** 2).mean()), np.sqrt((e[q] ** 2).mean()), e.reshape(-1, len(c))
if __name__ == "__main__":
    V = {"WebM": OLD, "MP4": WK + "/m", "average": WK + "/v"}; E = {}
    for k, d in V.items():
        x = np.load(d + "/src.npy").astype(float); fw = np.fromfile(d + "/a.f32", "<f4").reshape(-1, 2)[:int(151 * sr), 1].astype(float)
        for nm, z in (("forward copy only", fw), ("copies joined", x)):
            a = test(z); y, drop = takeoff(z); b = test(y); E[k, nm] = a[0], b[0]
            print(f"{k}, {nm}: error {a[0]:.2f} (zeros {a[1]:.2f}, 255s {a[2]:.2f}); library taken off {b[0]:.2f} (zeros {b[1]:.2f}, 255s {b[2]:.2f}); power that went away: 1:52-1:57 {100 * drop[112:117].mean():.1f} %, 1:57-2:06 {100 * drop[117:126].mean():.1f} %, 2:12-2:28 {100 * drop[132:148].mean():.1f} %, 0:08-1:48 {100 * drop[8:108].mean():.1f} %; loudness of the library against the seconds around: 1:50 to 2:14", " ".join("%.2f" % v for v in LEV[110:135]), flush=True)
            np.save(d + f"/clean_{nm[:4]}.npy", y.astype("f4"))
    o = E["WebM", "copies joined"][0]; print("old joined WebM %.2f; best %s; change %+.1f %%" % (o, min((v, k, i) for k, z in E.items() for i, v in enumerate(z)), 100 * (min(min(z) for z in E.values()) / o - 1)))
