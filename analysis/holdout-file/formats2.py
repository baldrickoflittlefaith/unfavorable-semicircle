"""formats2.py LETTERS.npz KEY.npy ADPCM_CUT.so [characters] : as formats.py, with a gain before the cut (adpcm_cut.c = analysis/harvest-bytes/adpcm.c with a cut added)."""
import sys, numpy as np, ctypes as C
from formats import key, curve, shift, f4, u1, av
L2 = C.CDLL(av[3]); L2.search.argtypes = [C.c_int, f4, f4, C.c_long, C.c_float, C.c_float, C.c_int, C.c_int, C.c_float, u1, f4]; CUT = .93
def follow(y, kind, gain, sig=.02, B=100):
    """y in full heights; returns codes, the decoded wave in full heights"""
    s = 2047*gain**-1/.945; z = np.ascontiguousarray(y*s, "f4"); o = np.zeros(len(z), "u1"); f = np.zeros(len(z), "f4"); L2.search(kind, z, np.ones(len(z), "f4"), len(z), max(sig*s, 3), CUT*s, B, 0, 0., o, f); return o, f/s
def miss(y, f): return 1e3*np.sqrt(np.mean((np.clip(y, -CUT, CUT)-np.clip(f, -CUT, CUT))**2))
def best_place(v): return int(np.argmin([np.mean(abs(shift(v, d/24)) < .9) for d in range(24)]))
if __name__ == "__main__":
    S = av[4] if len(av) > 4 else " eats"; GA = (1, 1.25, 1.6, 2, 2.5, 3.2, 4, 5, 6.4, 8); print("miss in 1/1000 of full height, lowest of 7 places round the wave's own; gains", GA)
    for s in S:
        g = [k for k in key if key[k] == s][0]; v, _ = curve(g); d0 = best_place(v); print(repr(s), "place", d0)
        for nm, kind, back in (("VOX", 0, 0), ("IMA", 1, 0), ("wrong table", 2, 0), ("VOX backwards", 0, 1), ("IMA backwards", 1, 1)):
            r = []
            for G in GA: r.append(min((miss(y, follow(y, kind, G)[1]), d) for d in range(-3, 4) for y in [shift(v, (d0+d)/24)[2000:4000][::-1 if back else 1]]))
            print("   %-14s" % nm, " ".join("%4.0f(%+d)" % q for q in r), flush=True)
