"""state.py SODIR VDIR DLL N FIRST KINDS [sim|back]: test 4 of CHECKS.txt. Finds a moment of LOCUS N at which the filter memory is certain and tries every state of the generators (gen.c) from there on.
sim: OUR simulated sound with a hidden Microsoft state instead of LOCUS. back: heights and bytes backwards (luck)."""
import sys, ctypes, time, numpy as np
from readnoise import soundtrack, L, NS; from filters import loglik, follow
LIP = np.array([2.033, -2.165, 1.959, -1.590, .6149]); vp = ctypes.c_void_p
def lib(d):
    g = ctypes.CDLL(d + "/gen.so"); g.run.restype = ctypes.c_long; g.run.argtypes = [ctypes.c_int, ctypes.c_uint32, vp, vp, ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_double, ctypes.c_long, ctypes.c_long, vp, vp, vp]; g.search.restype = None; g.search.argtypes = [ctypes.c_int, ctypes.c_uint64, vp, vp, ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_double, vp, vp, vp]; g.draws.restype = ctypes.c_uint32; g.draws.argtypes = [ctypes.c_uint32] * 2; return g
def run(g, k, s, e, lk, cut=-1e18, reset=0, phase=0):
    l = np.zeros(1); n = np.zeros(len(lk), "i4"); z = np.zeros(1, "u4"); e = np.ascontiguousarray(e, "f8"); m = g.run(k, int(s), e.ctypes.data, lk.ctypes.data, lk.shape[1], int(NS[0]), len(lk), cut, reset, phase, l.ctypes.data, n.ctypes.data, z.ctypes.data); return m, l[0], n, int(z[0])
def search(g, k, e, lk, cut=-30.):
    s = np.zeros(2, "u4"); n = np.zeros(2, "i8"); l = np.zeros(2); e = np.ascontiguousarray(e, "f8"); g.search(k, {0: 2**31, 1: 2**32, 2: 2**32, 3: 2**31 - 1}[k], e.ctypes.data, lk.ctypes.data, lk.shape[1], int(NS[0]), len(lk), cut, s.ctypes.data, n.ctypes.data, l.ctypes.data); return s, n, l
def moments(f, n, a, need=60):
    """ends of the longest stretches in which all paths agree: (length, place after it)"""
    z = np.flatnonzero(~a); r = np.diff(z) - 1; o = np.argsort(-r); return [(int(r[i]), int(z[i + 1])) for i in o if r[i] >= need and z[i] > 300]
if __name__ == "__main__":
    d, V, dll, N, a0, kinds = sys.argv[1:7]; mode = (sys.argv[7:] + [""])[0]; g = lib(d); N, a0 = int(N), int(a0); X, b = soundtrack(V, dll, N, a0, a0 + 60000)
    if mode == "sim":
        hid = 1234567890; m, _, t, _ = run(g, 0, hid, np.zeros(5), np.zeros((len(b), len(NS)), "f4")); v = np.maximum((b.astype(int) - 128) * 256 + t, -32768); X = np.c_[L[v & 255], -L[(v >> 8) & 255]] + np.random.default_rng(3).normal(0, 1, (len(b), 2)) * [.3, .42]
    if mode == "back": X, b = X[::-1].copy(), b[::-1].copy()
    lk = loglik(X, b); l, n, f, a = follow(d + "/path.so", LIP, lk); lk -= lk.max(1, keepdims=True); M = moments(f, n, a); print(f"LOCUS {N} from byte {a0} {mode}: free path {l:.3f} a value; longest agreements", M[:4], flush=True)
    for (r, p), k in [(q, int(k)) for k in kinds.split(",") for q in M[:2]]:
        e = (f - n)[p - 1:p - 6:-1]; t = time.time(); s, m, ll = search(g, k, e, lk[p:p + 5000]); print(f"  kind {k} from value {p}: best state {s[0]} followed {m[0]} values (log likelihood {ll[0]:.1f}, {ll[0]/max(m[0],1):.3f} a value); second {s[1]} followed {m[1]}; {time.time()-t:.0f} s", flush=True)
        if mode == "sim" and m[0] >= 1000: print("  hidden state found:", g.draws(hid, int(s[0])) == 2 * p)
        if m[0] >= 1000: print("  draws since start 1:", g.draws(1, int(s[0])) if k == 0 else "-"); break
