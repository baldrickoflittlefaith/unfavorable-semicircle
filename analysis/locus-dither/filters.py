"""filters.py SRC SO VDIR DLL N: test 3 of CHECKS.txt. Every filter is followed through ten stretches of 5,000 values of LOCUS N (path.c); mean log likelihood a value, then what is left of the noise. Also a check of the reader on OUR simulated sound with known n."""
import sys, ctypes, numpy as np
from readnoise import soundtrack, LOW, HIGH, NS; from candidates import filters, sim, lags
def loglik(X, b, s=.3, t=.42):
    """log likelihood of each n of NS from both heights; a share of 0.002 is allowed for wild values"""
    a = -.5 * ((X[:, :1] - LOW[b]) / s) ** 2; c = -.5 * ((X[:, 1:] - HIGH[b]) / t) ** 2; return (np.logaddexp(a, np.log(.002)) + np.logaddexp(c, np.log(.002))).astype("f4")
def follow(so, c, lk, kind=2):
    f = ctypes.CDLL(so).path; f.restype = ctypes.c_double; f.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_long] + [ctypes.c_void_p] * 3
    T = len(lk); n = np.empty(T, "i4"); g = np.empty(T); a = np.empty(T, "u1"); c = np.ascontiguousarray(c, "f8"); l = f(c.ctypes.data, len(c), kind, lk.ctypes.data, lk.shape[1], int(NS[0]), T, n.ctypes.data, g.ctypes.data, a.ctypes.data); return l / T, n, g, a.astype(bool)
if __name__ == "__main__":
    src, so, V, dll, N = sys.argv[1:6]; N = int(N); F = {k: v for k, v in filters(src).items() if not k.startswith("ges")}; lp = F["lip44"]; F["lip44 signs turned"] = -lp; F["lip44 order reversed"] = lp[::-1]; dirn = so.rsplit("/", 1)[0]
    R = np.random.default_rng(5); X, b = soundtrack(V, dll, N, 100000, 120000); t = sim(dirn + "/shape.so", lp, [], 2, len(b), seed=9); v = np.maximum((b.astype(int) - 128) * 256 + t, -32768); from readnoise import L; Y = np.c_[L[v & 255], -L[(v >> 8) & 255]] + R.normal(0, 1, (len(b), 2)) * [.3, .42]
    l, n, g, a = follow(so, lp, loglik(Y, b)); k = slice(500, -100); print(f"OUR SIMULATION: n read right {np.mean(n[k] == t[k]):.4f}; where all paths agree ({a[k].mean():.3f} of values) {np.mean((n == t)[k][a[k]]):.5f}; likelihood {l:.3f}")
    P = np.array([1e-9] * len(NS)); sh = np.bincount(sim(dirn + "/shape.so", lp, [], 2, 1000000) - NS[0], minlength=len(NS))[:len(NS)] / 1e6 + 1e-9; print("stretch".ljust(12), "white".rjust(8), *(k.rjust(8) for k in F)); W = []; res = []
    for a0 in np.linspace(50000, 4600000, 10).astype(int):
        X, b = soundtrack(V, dll, N, a0, a0 + 5000); lk = loglik(X, b); w = np.log((np.exp(lk) * sh).sum(1)).mean(); r = [follow(so, c, lk) for c in F.values()]; W.append([w] + [q[0] for q in r]); print(str(a0).ljust(12), *(f"{q:8.3f}" for q in W[-1]), flush=True); q = r[list(F).index("lip44")]; res.append((q[1] - q[2])[500:-100][q[3][500:-100]])
    W = np.array(W); print("best filter in each stretch:", [(["white"] + list(F))[i] for i in W.argmax(1)]); d = np.concatenate(res); print(f"left over with lip44 (output less filter): spread {d.std():.4f} (triangle and rounding: 0.5000), mean {d.mean():+.4f}, largest {np.abs(d).max():.3f} (limit 1.5), largest lag 1 to 50 {np.abs(lags(d)).max():.3f}, values where all paths agree {len(d)/ (10*4400):.3f}")
