"""The last few hundredths of a second of BRINE 3's stretch, after sound 64.  python -B after64.py CLEANDIR SIDES.npz"""
import sys, pathlib, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt
R = 44100; STEP = 101529; n = 99328; z = np.load(sys.argv[2]); C = (z["L"].astype(float) + z["R"])/2; so = butter(3, [40, 1700], "band", fs=R, output="sos"); w = np.sin(np.pi/2*(np.arange(1024)+.5)/1024)
CL = np.stack([sosfiltfilt(so, np.r_[np.zeros(4000), c, np.zeros(4000)])[4000:-4000] for c in C])
def go(name, anchor, t0, slot, true, L):
    x = np.load(next(q for q in pathlib.Path(sys.argv[1]).glob("*.npy") if q.name.startswith(name + "-"))).astype(float); a = int((t0-3)*22050); x = resample_poly(x[a:a+22050*14], 2, 1); xl = sosfiltfilt(so, x); c = CL[anchor-1]; p0 = int(round((t0 - a/22050)*R))
    lo, hi = 40000, 60000
    if name == "BRINE 3": lo, hi = 3000, 96000
    if name in ("BRINE 0",): lo, hi = 38000, 96000
    if name == "BRINE 9": lo, hi = 45000, 96000
    if name == "BRINE 7": lo, hi = 20000, 96000
    s, d, g = max((float(xl[p0+d+lo:p0+d+hi]@c[lo:hi]/np.linalg.norm(xl[p0+d+lo:p0+d+hi])/np.linalg.norm(c[lo:hi])), d, 0) for d in range(-300, 301)); u = xl[p0+d+lo:p0+d+hi]; g = (u@c[lo:hi])/(u@u)
    q = p0 + d + slot*STEP; seg = x[q-3000:q+L+1024].copy()*g; y = seg[3000:].copy(); t = y[:1024].copy(); y[:1024] = w*(w*t - w[::-1]*t[::-1]); y = y[:L]      # the coder's fade, done to BRINE too
    def low(v): F = np.fft.rfft(np.r_[v, np.zeros(8192-len(v))]); f = np.fft.rfftfreq(8192, 1/R); F[f > 1700] = 0; return np.fft.irfft(F)[:len(v)]
    y = low(y); D = np.stack([low(k[:L]) for k in C]); r = 1 - ((D - y)**2).sum(1)/((D**2).sum(1) + (y@y)); o = np.argsort(-r); oth = []
    for k in C:
        for b in range(2000, n-L-1100, 200): v = k[b:b+L].copy(); m = k[b:b+1024]; v[:1024] = w*(w*m - w[::-1]*m[::-1]); v = low(v); oth.append(1 - ((v-y)**2).sum()/(v@v + y@y))
    print(f"{name} after the anchor {anchor} ({s:.3f}), {1000*L/R:.0f} ms heard, true {true}: best {[(int(i+1), round(float(r[i]), 3)) for i in o[:4]]}, true sound's place {'-' if not true else int((r > r[true-1]).sum())+1}; best of other places in the sounds {max(oth):.3f}")
    return true and o[0]+1 == true
K = [("BRINE 2", 82, 105.057, 1, 30), ("BRINE 2", 82, 105.057, 2, 97), ("BRINE 7", 97, 83.556, 1, 13), ("BRINE 7", 97, 83.556, 2, 68), ("BRINE 8", 39, 101.540, 0, 39), ("BRINE 8", 39, 101.540, 1, 34), ("BRINE 0", 60, 133.915, 1, 50), ("BRINE 9", 11, 173.748, 1, 47)]
for L in (2000, 2800): print("known, right first:", sum(bool(go(*k, L)) for k in K), "of 8"); go("BRINE 3", 64, 131.593, 1, None, L)
