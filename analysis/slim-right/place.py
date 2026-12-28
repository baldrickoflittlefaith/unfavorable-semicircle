"""place.py VDIR [SLIM0|SLIM1]: P8 (c) of CHECKS.txt. The exact VOX decoder follows the sound at 24 places in the step; rivals: IMA, a wrong step table, backwards. VDIR holds the values of read.py and adpcm.so (built from analysis/harvest-bytes/adpcm.c)."""
import sys, ctypes as C, numpy as np
V = sys.argv[1]; L = C.CDLL(V+"/adpcm.so"); f4 = np.ctypeslib.ndpointer(np.float32, flags="C"); u1 = np.ctypeslib.ndpointer(np.uint8, flags="C"); L.search.argtypes = [C.c_int, f4, f4, C.c_long, C.c_float, C.c_int, C.c_int, C.c_float, u1, f4]; S = 2047/128.7
def search(y, kind=0, sig=24., B=200, w=None):
    z = np.ascontiguousarray(y*S, np.float32); o = np.zeros(len(z), np.uint8); f = np.zeros(len(z), np.float32); L.search(kind, z, np.ones(len(z), np.float32) if w is None else np.ascontiguousarray(w, np.float32), len(z), sig, B, 0, 0., o, f); return o, f/S
def shift(x, d):
    """x read d steps later (band-limited)"""
    n = len(x); F = np.fft.rfft(x); return np.fft.irfft(F*np.exp(2j*np.pi*np.arange(len(F))/n*d), n)
def miss(y, f): e = y-f; return float(np.sqrt((e**2).mean())), float(np.median(np.abs(e)))
if __name__ == "__main__":
    for nm in sys.argv[2:] or ["SLIM0"]:
        x = np.load(f"{V}/{nm}.npy").astype("f8"); T = [int(len(x)*q) for q in (.04, .22, .41, .63, .85)]; print(nm, "root mean square miss / middle miss, units of 1/128, mean of 5 stretches; place in 1/24 step")
        for d in range(-12, 12):
            y = shift(x, d/24); r = []
            for a in T: s = y[a:a+3000]; r.append([v for q in ((s, 0), (s, 1), (s, 2), (s[::-1], 0)) for v in miss(q[0], search(*q)[1])])
            m = np.mean(r, 0); print("%4d  VOX %.2f / %.2f   IMA %.2f / %.2f   wrong table %.2f / %.2f   backwards %.2f / %.2f" % (d, *m), "| VOX, each stretch", [round(v[0], 2) for v in r], flush=True)
