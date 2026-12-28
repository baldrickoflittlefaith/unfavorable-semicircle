"""cycle.py : P8 (b) of CHECKS.txt. Every pattern of four half bytes, repeated for ever, through a VOX and an IMA decoder (tables and rules as published). Which patterns settle at the four heights of SLIM's resting group? No free scale.
Needs only the measured means (kind.txt). Units: 1/128 of full height."""
import itertools, numpy as np
VOX = [16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552]
IMA = [7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767]
ADJ = np.array([-1, -1, -1, -1, 2, 4, 6, 8]); MEAS = {"SLIM0": [8.2, -85.4, -128.7, -80.2], "SLIM1": [8.1, -88.4, -128.6, -77.0]}
C = np.array(list(itertools.product(range(16), repeat=4)))
def run(T, top):
    T = np.array(T); p = np.zeros(len(C), int); i = np.zeros(len(C), int); H = np.zeros((len(C), 8))
    for t in range(808):
        c = C[:, t % 4]; s = T[i]; d = (s >> 3)+(s >> 2)*(c & 1)+(s >> 1)*(c >> 1 & 1)+s*(c >> 2 & 1); p = np.clip(p+np.where(c & 8, -d, d), -top-1, top); i = np.clip(i+ADJ[c & 7], 0, len(T)-1)
        if t >= 800: H[:, t-800] = p
    return H*128/(top+1)
if __name__ == "__main__":
    for name, T, top in (("VOX", VOX, 2047), ("IMA", IMA, 32767)):
        H = run(T, top); print(name, "patterns that move by over 20 units:", int((np.ptp(H, axis=1) > 20).sum()), "of", len(C))
        for nm, m in MEAS.items():
            e = np.sqrt(((H[:, :4]-np.array(m))**2).mean(1)); o = np.argsort(e)[:6]
            print(" ", nm, "nearest:", [("".join("%X" % v for v in C[k]), "miss %.1f" % e[k], H[k, :4].round(1).tolist(), "steady" if np.abs(H[k, :4]-H[k, 4:]).max() < 1 else "not steady") for k in o])
    # added 24 December 2026, after tone.py: the wave holds only the middle and the quarter-clock wave. Which patterns give the measured pair?
    for name, T, top in (("VOX", VOX, 2047), ("IMA", IMA, 32767)):
        h = run(T, top)[:, :4]; m = h.mean(1); a = np.hypot(h[:, 0]-h[:, 2], h[:, 1]-h[:, 3])/2; d = np.maximum(np.abs(m+82.55), np.abs(a-90.86)); k = np.flatnonzero(d < .5); print(name, "patterns within 0.5 of the fitted middle -82.55 and size 90.86:", len(k), ["".join("%X" % v for v in C[j]) for j in k][:40], "nearest %.2f" % d.min())
