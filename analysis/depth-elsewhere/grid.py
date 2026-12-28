"""DEPTH's exact cuts (depth-order/edges.py and fold.py) on the cleaned BRINE stretches.  python -B grid.py CLEANDIR EDGES.npz FOLD.npz
For every stretch where the recording is heard: the exact start of each sound in samples of 44.1 kHz, then every slot 101,529 samples before or after, scored only where the recording is on."""
import sys, pathlib, numpy as np
from scipy.signal import resample_poly, butter, sosfiltfilt, correlate
R = 11025; so = butter(4, [250, 1700], "band", fs=R, output="sos"); STEP = 101529/4
m = np.load(sys.argv[2])["med"].astype(float); s0 = np.load(sys.argv[3])["S0"].copy(); s0[35] -= 798        # sound 36's start as corrected in join.py
C = np.stack([sosfiltfilt(so, resample_poly(a, 1, 4))[s//4:s//4 + 99328//4] for a, s in zip(m, s0)]); L = C.shape[1]; ph = (s0 % 4)/4
def off(x, a, g):
    """the control: the same stretch of BRINE against every other alignment of all 100 cuts (over 0.1 s off the grid), and the same part of each cut against 40 other places in x"""
    i, j = max(a[0], g), min(a[1], g+L); W = x[i:j]; W = W/np.linalg.norm(W); top = 0
    for c in C:
        if len(c) - len(W) > 5: q = correlate(c, W, "valid", "fft"); e = np.r_[0, np.cumsum(c**2)]; q = q/np.sqrt(e[len(W):] - e[:-len(W)] + 1e-9); q[max(0, i-g-1102):i-g+1103] = 0; top = max(top, q.max())
    rng = np.random.default_rng(1)
    for d in rng.choice([-1, 1], 40)*rng.integers(1103, R, 40):
        if i+d < 0 or j+d > len(x): continue
        u = x[i+d:j+d]; top = max(top, max(u @ c[i-g:j-g] / (np.linalg.norm(u)*np.linalg.norm(c[i-g:j-g]) + 1e-9) for c in C))
    return top
def best(x, a, lo, hi):
    """|score| of each cut with its start in lo..hi samples, only over a's part inside x[on]"""
    out = []
    for c in C:
        r = []
        for p in range(lo, hi):
            i, j = max(a[0], p), min(a[1], p+L); u, v = x[i:j], c[i-p:j-p]; r.append(u @ v / (np.linalg.norm(u)*np.linalg.norm(v) + 1e-9))
        r = np.array(r); k = r.argmax(); out.append((r[k], k + lo))
    return out
G = [("BRINE 0", 33.6, 35.7), ("BRINE 0", 105.0, 107.0), ("BRINE 0", 134.4, 137.4), ("BRINE 2", 104.4, 110.3), ("BRINE 3", 130.4, 134.2), ("BRINE 7", 83.7, 89.6), ("BRINE 8", 98.4, 105.7), ("BRINE 9", 174.3, 177.8)]
for name, a, b in G:
    f = next(q for q in pathlib.Path(sys.argv[1]).glob("*.npy") if q.name.startswith(name + "-")); raw = np.load(f).astype(float)[::1]; t0 = a - 3
    y = resample_poly(raw[int(max(0, t0)*22050):int((b+3)*22050)], 1, 2); x = sosfiltfilt(so, y)
    # when the recording is on: 130 to 150 Hz tone, 20 ms steps, half of its usual level
    h = sosfiltfilt(butter(2, [132, 150], "band", fs=R, output="sos"), y); e = np.sqrt(np.convolve(h**2, np.ones(441)/441, "same")); q = np.median(e[int(3.4*R):int((b-a+2.6)*R)]); k = np.flatnonzero(e > .45*q); k = k[(k > 2.8*R) & (k < (b-a+3.2)*R)]; on = (k[0], k[-1])
    full = []
    for i, c in enumerate(C):
        r = correlate(x, c, "valid", "fft") / np.linalg.norm(c); cs = np.r_[0, np.cumsum(x**2)]; r /= np.sqrt(cs[L:] - cs[:-L] + 1e-9); p = int(r.argmax()); full.append((float(r[p]), i+1, p))
    full.sort(reverse=True); v, i, p = full[0]
    print(f"{name}: on from {on[0]/R+t0:.2f} to {on[1]/R+t0:.2f} s ({(on[1]-on[0])/R:.2f} s) | surest sound {i} at {p/R+t0:.3f} s, score {v:.3f}")
    n0 = int(np.ceil((on[0] - p - L)/STEP)); n1 = int(np.floor((on[1] - p)/STEP))
    for n in range(n0, n1+1):
        g = int(round(p + n*STEP)); part = min(on[1], g+L) - max(on[0], g)
        if part < .15*R: continue
        o = best(x, on, g-12, g+13); r = sorted(((v, k+1, q) for k, (v, q) in enumerate(o)), reverse=True)
        w = off(x, on, g); ok = r[0][0] > w and abs(r[0][2]-g)*4 <= 12
        print(f"   slot {n:+d} from {g/R+t0:.3f} s, {part/R:.2f} of 2.25 s heard: " + ", ".join(f"sound {k} {v:.3f} ({(q-g)*4:+d} samples)" for v, k, q in r[:3]) + f" | best off the grid {w:.3f} | {'READ' if ok else 'not read'}")
