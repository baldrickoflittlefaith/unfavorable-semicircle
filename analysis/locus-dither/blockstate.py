"""blockstate.py SODIR VDIR DLL N PLACE KINDS [sim|back]: test 4 from a block's start (PLACE = byte of the soundtrack, from blocks.py): every state of the generator (0 Microsoft, 3 macOS), Audacity's own arithmetic. sim: OUR sound with a hidden state; back: the same place read backwards."""
import sys, ctypes, time, numpy as np
from readnoise import soundtrack, L, NS; from filters import loglik; from state import lib, vp
def setup(d):
    g = lib(d); g.block.restype = ctypes.c_long; g.block.argtypes = [ctypes.c_int, ctypes.c_uint32, ctypes.c_int, vp, vp, ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_double, vp, vp, vp]; g.searchblock.restype = None; g.searchblock.argtypes = [ctypes.c_int, ctypes.c_int, vp, vp, ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_double, vp, vp]; return g
def block(g, k, s, b, lk, wide=0, cut=-1e18):
    q = ((b.astype("f4") - 128) * 256).astype("f4"); l = np.zeros(1); n = np.zeros(len(b), "i4"); z = np.zeros(1, "u4"); m = g.block(k, int(s), wide, q.ctypes.data, lk.ctypes.data, lk.shape[1], int(NS[0]), len(b), cut, l.ctypes.data, n.ctypes.data, z.ctypes.data); return m, l[0], n, int(z[0])
def searchblock(g, k, b, lk, wide=0, cut=-30.):
    q = ((b.astype("f4") - 128) * 256).astype("f4"); s = np.zeros(2, "u4"); m = np.zeros(2, "i8"); g.searchblock(k, wide, q.ctypes.data, lk.ctypes.data, lk.shape[1], int(NS[0]), len(b), cut, s.ctypes.data, m.ctypes.data); return s, m
def heights(b, n, seed=3): v = np.maximum((b.astype(int) - 128) * 256 + n, -32768); return np.c_[L[v & 255], -L[(v >> 8) & 255]] + np.random.default_rng(seed).normal(0, 1, (len(b), 2)) * [.3, .42]
def level(X, b): k = loglik(X, b); return k - k.max(1, keepdims=True)
if __name__ == "__main__":
    d, V, dll, N, p, kinds = sys.argv[1:7]; mode = (sys.argv[7:] + [""])[0]; g = setup(d); N, p = int(N), int(p); X, b = soundtrack(V, dll, N, p, p + 5000)
    if mode == "sim": X = heights(b, block(g, 0, 1234567890, b, np.zeros((len(b), len(NS)), "f4"))[2])
    if mode == "back": X, b = X[::-1].copy(), b[::-1].copy()
    lk = level(X, b)
    for k in map(int, kinds.split(",")):
        t = time.time(); s, m = searchblock(g, k, b, lk); w = block(g, k, s[0], b, lk); print(f"LOCUS {N}, block at byte {p} {mode}, kind {k}: best state {s[0]} followed {m[0]} values; second {s[1]} {m[1]}; {time.time()-t:.0f} s", flush=True)
        if m[0] >= 60: print(f"  log likelihood over {len(b)} values {w[1]:.0f}; draws since start 1: {g.draws(1, int(s[0])) if k == 0 else '-'}", flush=True)
