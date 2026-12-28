"""BRINE 0 at 105 s, the one stretch the grid didn't settle: every phase of the grid, both cuts chosen freely, forwards and backwards. Score = share of the stretch's energy explained, as a correlation.
BRINE 9's stretch goes through the same thing as a known case.  python -B odd_one.py CLEANDIR EDGES.npz FOLD.npz [lowest Hz, 250]"""
import sys, pathlib, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt, correlate
R = 11025; LOW = float(sys.argv[4]) if len(sys.argv) > 4 else 250; so = butter(3, [LOW, 1700], "band", fs=R, output="sos"); STEP = 101529//4
m = np.load(sys.argv[2])["med"].astype(float); s0 = np.load(sys.argv[3])["S0"].copy(); s0[35] -= 798
C = np.stack([sosfiltfilt(so, resample_poly(a, 1, 4))[s//4:s//4 + 99328//4] for a, s in zip(m, s0)]); L = C.shape[1]
for name, a, b in (("BRINE 9", 174.66, 177.66), ("BRINE 0", 105.24, 106.74)):
    f = next(q for q in pathlib.Path(sys.argv[1]).glob("*.npy") if q.name.startswith(name + "-")); y = resample_poly(np.load(f).astype(float)[int((a-1)*22050):int((b+1)*22050)], 1, 2)
    x = sosfiltfilt(so, y)[R:R+int((b-a)*R)]; n = len(x); E = (x**2).sum()
    for way, K in (("forwards", C), ("backwards", C[:, ::-1])):
        X = np.pad(x, L); g = []                                             # start p from -L to n
        for c in K: r = correlate(X, c, "valid", "fft"); w = np.pad(np.ones(n), L); e = np.maximum(correlate(w, c**2, "valid", "fft"), 1e-3*(c**2).sum()); g.append(r*np.abs(r)/e)
        g = np.array(g); who = g.argmax(0); v = np.maximum(g.max(0), 0); P = np.arange(-L, n+1); tot = np.zeros(STEP)
        for q in range(len(P)): tot[P[q] % STEP] += v[q]
        o = int(tot.argmax()); ps = [p for p in P if p % STEP == o]; far = tot.copy(); far[max(0, o-200):o+201] = 0
        print(f"{name} {way}: best phase explains {np.sqrt(tot[o]/E):.3f}, next phase {np.sqrt(far.max()/E):.3f}:", [(f"sound {who[p+L]+1} from {a+p/R:.4f} s", round(float(np.sqrt(v[p+L]/E)), 2)) for p in ps])
