"""Shared pieces: bits and numbers of a GSM frame, the decoder of solve.cpp, and the whitened problem for one held block."""
import ctypes as C, numpy as np
W = [6,6,5,5,4,4,3,3] + ([7,2,2,6] + [3]*13)*4; NAMES = ["LAR"]*8 + (["lag","gain","grid","size"] + ["pulse"]*13)*4
ST = np.dtype([("h","i2",120),("lar","i2",8),("v","i2",9),("msr","i2"),("nrp","i2")]); K = 57
def unpack(f):
    b = np.unpackbits(np.asarray(f, np.uint8))[4:]; o = []; i = 0
    for w in W: o.append(int("".join(map(str, b[i:i+w])), 2)); i += w
    return np.array(o, np.int32)
def bits(p): return np.array([int(c) for v, w in zip(p, W) for c in format(int(v), f"0{w}b")], np.uint8)
def pack(p): return np.packbits(np.concatenate([[1,1,0,1], bits(p)]).astype(np.uint8)).tobytes()
OWN = np.repeat(np.arange(76), W)
class Solver:
    def __init__(s, so):
        s.l = C.CDLL(so); assert s.l.stsize() == ST.itemsize
    def decode(s, p, st):
        p = np.ascontiguousarray(p, np.int32); o = np.zeros(160, np.int16); s.l.decode1(p.ctypes.data_as(C.c_void_p), st.ctypes.data_as(C.c_void_p), o.ctypes.data_as(C.c_void_p)); return o
    def solve(s, prob, st, steps, hot=300., mid=1., end=1., seed=1, m=None, every=4, lar=None, pw=(1.,.6,.3,0.)):
        n = len(st); FP = C.POINTER(C.c_float); A = (FP*4)(*[a.ctypes.data_as(FP) for a, _ in prob]); b = (FP*4)(*[v.ctypes.data_as(FP) for _, v in prob]); v = lambda a: a.ctypes.data_as(C.c_void_p)
        out = np.zeros((n, 76), np.int32); e = np.zeros(n); fr = np.zeros(n, np.int32); so = np.zeros(n, ST); q = np.array(steps, np.int32); st = np.ascontiguousarray(st)
        lar0 = np.zeros((1, 8), np.int32) if lar is None else np.ascontiguousarray(lar, np.int32); pm = lar0.mean(0).astype(np.float32); pc = np.ascontiguousarray(np.linalg.inv(np.cov(lar0.T) + np.eye(8)) if lar is not None and lar0.shape[1] == 8 else np.eye(8), np.float32)
        s.l.solve(A, b, n, v(st), v(q), C.c_double(hot), C.c_double(mid), C.c_double(end), C.c_uint64(seed), v(m[0]), v(m[1]), every, v(lar0), 0 if lar is None else len(lar0) if lar0.shape[1] == 8 else -len(lar0), v(pm), v(pc), v(np.array(pw, np.float32)), v(out), v(e), v(fr), v(so)); return out, e, fr, so
    def lars(s, m, e, edge, st, chains=16, steps=600, hot=20., end=1., seed=1, start=None):
        "samples of the 8 LAR numbers that suit the block, whatever its pulses are"
        N = np.ascontiguousarray(np.where(HK == 0, 1., .5)*e[HK], np.float32); y = np.ascontiguousarray(PHI @ m, np.float32); q = np.ascontiguousarray(edge + (np.abs(m) > .93)*.5, np.float32); P = np.ascontiguousarray(PHI, np.float32)
        out = np.zeros((chains, 8), np.int32); eo = np.zeros(chains); ao = np.zeros((chains, 4), np.float32); v = lambda a: a.ctypes.data_as(C.c_void_p); st = np.ascontiguousarray(st); sp = None if start is None else np.ascontiguousarray(start, np.int32)
        s.l.lars(v(P), v(y), v(N), v(q), len(y), v(st), len(st), chains, steps, C.c_double(hot), C.c_double(end), C.c_uint64(seed), None if sp is None else v(sp), v(out), v(eo), v(ao)); return out, eo, ao
def fresh(n=1): a = np.zeros(n, ST); a["nrp"] = 40; return a
t = np.arange(160); PHI = np.concatenate([np.ones((1,160))/160] + [np.stack([np.cos(2*np.pi*k*t/160), -np.sin(2*np.pi*k*t/160)])/160 for k in range(1, K+1)]); HK = np.concatenate([[0]] + [[k, k] for k in range(1, K+1)])
def held(y, a, b, noise=2.0, snr=25.):
    """the averaged block of the frames a..b-1 of clip y, its noise per harmonic (measured from the repeats, blended with a usual value), extra noise at the block's edges (the neighbours leak in through the band limit)"""
    f = y[a*160:b*160].reshape(-1, 160); n = len(f); m = f.mean(0); g = f[1:-1] if n >= 5 else f; q = len(g)
    if n >= 5: m = m + ((f[1:-1].sum(0) + (f[0] + f[-1])*0) / (n-2) - m) * (n >= 8)      # many repeats: only the inner ones
    F = np.fft.rfft(g, axis=1)/160; M = F.mean(0); sg = (abs(M[1:K+1])**2).sum(); e = (abs(F - M)**2).sum(0)
    e = np.convolve(np.pad(e, 2, mode="edge"), [.1,.2,.4,.2,.1], "valid"); e = (e + 2*sg*10**(-snr/10)/K)/(q - 1 + 2); e = np.maximum(e, sg*10**-3.2/K)*noise/(n-2 if n >= 8 else n) + 1e-9
    d = np.arange(160)+1.; edge = np.zeros(160) if n >= 8 else ((.2/d)**2 + (.2/d[::-1])**2)/n**2
    return m, e[:K+1], edge
def problem(m, e, edge, g=1.0):
    """whitened error of the first 40, 80, 120, 160 samples. sound - measured = coding noise + the part above the band limit, which is unknown but about as loud as the top of the band"""
    P = abs(np.fft.rfft(m)/160)**2; v = np.full(81, 2*P[44:K+1].mean() + 1e-9); v[:K+1] = e; k = np.fft.irfft(v*160, 160); Cv = k[(t[:, None] - t) % 160] + np.diag(edge); out = []
    for n in (40, 80, 120, 160):
        U = np.linalg.inv(np.linalg.cholesky(Cv[:n, :n])); out.append((np.ascontiguousarray(U*g, np.float32), np.ascontiguousarray(U @ m[:n], np.float32)))
    top = np.abs(m) > .93; mt = np.where(top, np.sign(m)*1.4, m); Uq = np.linalg.inv(np.linalg.cholesky(Cv + np.diag(top*.25)))
    return out, (np.ascontiguousarray(Uq, np.float32), np.ascontiguousarray(mt, np.float32))
