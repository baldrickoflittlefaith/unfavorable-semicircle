"""Test 6: do soundtracks follow one another?   python -B join.py > join.txt   For each ordered pair the best overlap from 0.02 to 0.5 s and its likeness, left and right"""
from lib import *; SRF = 44100
import itertools
def white(x, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SRF); p = np.abs(X) ** 2; k = max(1, int(40 * len(x) / SRF)); c = np.r_[0, np.cumsum(p)]; i = np.arange(len(p)); lo = np.maximum(i - k // 2, 0); h = np.minimum(i + k // 2 + 1, len(p)); a = (c[h] - c[lo]) / (h - lo); return np.fft.irfft(X / np.sqrt(a + 1e-6 * a.max() + 1e-20) * ((f > 60) & (f < hi)), len(x))
def ends(f): A = RL.dec(f, SRF); hi = 12000 if "BELT" in str(f) else 2300; return A, np.stack([white(a[-3 * SRF:], hi) for a in A]), np.stack([white(a[:3 * SRF], hi) for a in A]), A.shape[1] / SRF
def fit(x, y):                                   # last d of x against first d of y, both sides together and apart
    lo, hi = int(.02 * SRF), int(.5 * SRF); r = np.zeros((2, hi)); n = 2 ** 17
    for c in (0, 1):
        a = x[c][-hi:].astype(float); b = y[c][:hi].astype(float); C = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n)      # sum a[i] b[i+k]; a's part from hi-d: k = -(hi-d)
        ea = np.cumsum(a[::-1] ** 2); eb = np.cumsum(b ** 2)
        for d in range(lo, hi): r[c, d] = C[-(hi - d)] / np.sqrt(ea[d - 1] * eb[d - 1] + 1e-12)
    m = r.min(0); d = int(m[lo:].argmax()) + lo; return d / SRF * 1000, r[0, d], r[1, d]
if __name__ == "__main__":
    F = {"BR%d" % v: path(v) for v in VID}; F |= {"BE%d" % v: P / ("stabilitory-newing-BELT/⊕BELT %d.mp4" % v) for v in (4, 14, 15, 9)}; E = {k: ends(f) for k, f in F.items()}; print("lengths", {k: round(e[3], 4) for k, e in E.items()}); o = []
    for a, b in itertools.permutations(F, 2):
        if a[:2] == b[:2]: d, l, r = fit(E[a][1], E[b][2]); o.append((min(l, r), a, b, d, l, r))
    for v, a, b, d, l, r in sorted(o, reverse=True)[:30]: print("%s then %s: overlap %.2f ms, likeness left %.3f right %.3f" % (a, b, d, l, r))
