"""candidates.py SRC SO VDIR DLL N FIRST COUNT: tests 2 of CHECKS.txt. Every candidate is SIMULATED BY US (shape.c) with LOCUS N's own library bytes, turned into A-law heights, given the measured reading error, and compared with the sound:
shares of the low byte's classes, and correlation of the low byte's heights at lags 1 to 50. SRC = folder with SoX's dither.c, from which the published filter numbers are read as text."""
import sys, re, ctypes, numpy as np
from readnoise import soundtrack, LOW, NS, L
def filters(src):
    t = open(src + "/sox-dither.c").read(); return {m[1]: np.array([float(q) for q in re.sub(r"/\*.*?\*/", "", m[2], flags=re.S).replace("\n", " ").split(",") if q.strip()]) for m in re.finditer(r"static double const (\w+)\[\] =\s*\{(.*?)\};", t, re.S)}
def sim(so, c, ar, kind, n, reset=0, seed=1):
    o = np.empty(n, "i4"); f = ctypes.CDLL(so).shape; f.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_long]; c = np.ascontiguousarray(c, "f8"); ar = np.ascontiguousarray(ar, "f8"); f(c.ctypes.data, len(c), ar.ctypes.data, len(ar), kind, reset, seed, o.ctypes.data, n); return o
def lowheight(b, n): return L[np.maximum((b.astype(int) - 128) * 256 + n, -32768) & 255]
CL = np.array([3.4, -21.5, -20.5, -23.5, -22.5, -17.5, -16.5, -19.5, -18.5, -31.5, -30.5, -29.5, -28.5, -27.5, -26.5, -25.5, -24.5]); NAME = "below0 0 1 2 3 4 5 6 7 8up".split()
def shares(x):
    k = np.concatenate([np.abs(x[i:i + 200000, None] - CL).argmin(1) for i in range(0, len(x), 200000)]); return np.bincount(np.minimum(k, 9), minlength=10) / len(x)
def lags(x, m=50): x = x - x.mean(); return np.array([(x[k:] * x[:-k]).mean() for k in range(1, m + 1)]) / x.var()
def cands(src):
    F = filters(src); z = np.zeros(0); C = [("no dither (all programs)", z, z, 0), ("rectangle", z, z, 1), ("triangle, plain", z, z, 2)]
    for k, c in F.items(): C.append((k + " + triangle", *((c[:4], -c[4:]) if k.startswith("ges") else (c, z)), 2))
    return C
if __name__ == "__main__":
    src, so, V, dll, N, a, m = sys.argv[1:8]; N, a, m = int(N), int(a), int(m); X, b = soundtrack(V, dll, N, a, a + m); g = b > 0; x = X[:, 0].astype("f8"); S = shares(x[g]); G = lags(x); near = CL[np.abs(x[:200000, None] - CL).argmin(1)]; sd = float(np.median(np.abs(x[:200000] - near)) / .6745)
    print(f"LOCUS {N}, library bytes {a} on, {m}: reading error of the low bytes {sd:.3f}"); print("measured".ljust(28), *(f"{q:.3f}" for q in S), "| lags 1-6", *np.round(G[:6], 3)); R = np.random.default_rng(1); print("candidate".ljust(28), *NAME, "| half summed difference | largest lag difference")
    if sys.argv[8:] : exit()
    for nm, c, ar, k in cands(src):
        n = sim(so, c, ar, k, m); h = lowheight(b, n) + R.normal(0, sd, m); s = shares(h[g]); r = lags(h); print(nm.ljust(28), *(f"{q:.3f}" for q in s), f"| {np.abs(s - S).sum() / 2:.3f} | {np.abs(r - G).max():.3f} | lags", *np.round(r[:6], 3), f"| n: spread {n.std():.2f}, {n.min()} to {n.max()}")
