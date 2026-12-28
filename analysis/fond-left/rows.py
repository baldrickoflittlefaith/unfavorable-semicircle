"""Do the short repeats of the averaged passage come at one lag (rows of a file) or many (pitch)?  Then the clock test on the passage as one piece.  PY -B rows.py WORK"""
import sys, numpy as np
from scipy.fft import rfft, irfft
sys.argv, W = sys.argv[:1], sys.argv[1]; SR = 44100
from clock import jumps, spectrum
from scipy.ndimage import median_filter
m = np.fromfile(W + "/loop.f32", "f4"); s = np.where(m > np.median(m), 1, -1).astype("f4"); r = np.random.default_rng(2)
def surrogate(x): X = rfft(x - x.mean()); return irfft(np.abs(X) * np.exp(2j * np.pi * r.random(len(X))), len(x))
def best(x):
    s = np.sign(x - np.median(x)).astype("f4"); o = []
    for p in range(0, len(s) - SR, SR):
        a = s[p:p + SR] - s[p:p + SR].mean(); z = irfft(np.abs(rfft(a, 2 * SR)) ** 2)[:SR]; z = z / z[0] / (1 - np.arange(SR) / SR); k = max(int(.005 * SR), np.flatnonzero(z < 0)[0]); j = k + z[k:int(.4 * SR)].argmax(); o.append((z[j], j / SR * 1000))
    return np.array(o)
b = best(m); y = best(surrogate(m)); t = np.percentile(y[:, 0], 99); g = b[b[:, 0] > t]; L = np.sort(g[:, 1]); n = max(((L > c / 1.01) & (L < c * 1.01)).sum() for c in L)
print(f"{len(g)} of {len(b)} pieces above {t:.3f}; most at one lag within 1%: {n}; lags, ms: 10% {np.percentile(L,10):.1f}, half {np.median(L):.1f}, 90% {np.percentile(L,90):.1f}"); print("strongest pieces (s, likeness, lag ms):", [(int(i), round(float(b[i, 0]), 2), round(float(b[i, 1]), 1)) for i in np.argsort(-b[:, 0])[:12]])
t = jumps(m); f, P, _ = spectrum(np.r_[t, 258.1957], 258.19); H = P / np.interp(np.arange(len(P)), np.arange(0, len(P), 5000), [np.median(P[max(0, i - 5000):i + 5000]) for i in range(0, len(P), 5000)]); o = np.argsort(-H)[:5]
print(f"averaged passage, one piece, {len(t)} jumps: highest lines", [(round(float(f[i]), 3), "height %.1f" % H[i], "R %.3f" % P[i] ** .5) for i in o], "; luck alone gives about %.0f" % (np.log(len(P)) / np.log(2)))
