"""band.py RECORD > band.txt : the broad band of noise that sinks through the spectrogram of RETIO. From the project folder, as check.py.
For each 10 s: the record is subtracted with one steady filter (as in check.py), and the power that remains at 100 to 760 Hz is averaged and smoothed over a third of an octave (as power per octave). Given: the pitch at which it is highest below 1:36 and, after that, highest at least a sixth of an octave away from the falling notes; and the pitch that halves the power.
The same for the record alone. Then a straight line through the highest points from 0 to 130 s, and the course of the falling notes for comparison."""
import sys, numpy as np; from check import *; from scipy.ndimage import gaussian_filter1d as gf; from scipy.interpolate import PchipInterpolator
a = snd(F); b = np.r_[np.zeros(3811), snd(sys.argv[1])][:len(a)]; b = np.r_[b, np.zeros(len(a) - len(b))]
f, t, X = stft(a, R, nperseg=8192, noverlap=6144); _, _, Y = stft(b, R, nperseg=8192, noverlap=6144); H = (X * Y.conj()).sum(1) / ((np.abs(Y) ** 2).sum(1) + 1e-12); Z = X - H[:, None] * Y
g = 100 * 2 ** (np.arange(0, 281) / 96); P = PchipInterpolator([100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200], [-10.48, -8.59, -6.58, -4.47, -2.27, .01, 2.36, 4.76, 7.2, 9.68, 12.18], extrapolate=True)
def row(S, s):
    p = np.median(np.abs(S[:, (t >= s) & (t < s + 10)]) ** 2, 1); q = np.interp(g, f, p) * g; q = gf(q, 14); free = np.ones(len(g), bool)
    if s >= 90: free = np.min([np.abs(np.log2(g / (n * o * 2 ** (-P(s + 5) / 12)))) for n in (398, 355) for o in (1, 2, 4)], 0) > 1 / 6
    c = np.cumsum(q) / q.sum(); return g[np.where(free, q, 0).argmax()], g[np.searchsorted(c, .5)]
T = np.arange(0, 200, 10); A = [row(Z, s) for s in T]; B = [row(Y, s) for s in T]
print("middle, s | remainder: highest at, half of the power below (Hz) | record alone, the same")
for s, x, y in zip(T, A, B): print("%5d | %4.0f %4.0f | %4.0f %4.0f" % (s + 5, *x, *y))
for n, V in (("remainder", A), ("record", B)):
    u = (T + 5)[:13]; v = 12 * np.log2([x[0] for x in V[:13]]); k = np.polyfit(u, v, 1); print("%s, 0 to 130 s: highest point moves %+.3f semitones a second; scatter about the line %.1f semitones; order of time and pitch agrees %.2f" % (n, k[0], (v - np.polyval(k, u)).std(), np.corrcoef(np.argsort(np.argsort(u)), np.argsort(np.argsort(v)))[0, 1]))
# Added after the table above had been seen. The course of the falling notes was fitted by analysis/retio-rest/straight.py on 98 to 202 s only; carried back to 0 s it is a prediction for the band.
v0, v1, v2 = .23143868, .03353272, -.01450443; M = 149.96; course = lambda s: (lambda u: v0 * u + v1 * u ** 2 / 100 + v2 * u ** 3 / 7500)(np.asarray(s, float) - M)
for i0, i1 in ((0, 8), (8, 14)):
    s = T[i0:i1] + 5; m = 12 * np.log2(np.array([x[0] for x in A[i0:i1]])); e = -course(s); d = (m - m.mean()) - (e - e.mean()); print("%d to %d s: the band sinks by %.1f semitones; predicted %.1f; differences from the predicted course %s" % (s[0], s[-1], m[0] - m[-1], e[0] - e[-1], " ".join("%+.1f" % x for x in d)))
# Mark, set before this step was run: of 41 multiples of the course, -2 to +2, the one near 1 (0.8 to 1.2) must gather the remainder of 2 to 84 s best, and the record alone must not choose it.
G = 100 * 2 ** (np.arange(0, 281) / 96)
def gather(S, w0, w1):
    k = (t >= w0) & (t < w1); L = np.log(np.stack([np.interp(G, f, c) for c in np.abs(S[:, k]).T ** 2]).T + 1e-9); L = gf(L, 6, axis=0); L -= L.mean(0); o = []; tt = t[k]; c = course(tt) - course((w0 + w1) / 2)
    for q in np.arange(-20, 21) / 10:
        r = np.arange(281)[:, None] - q * c[None] * 8; i = np.round(r).astype(int); ok = (i >= 0) & (i < 281); V = np.where(ok, L[np.clip(i, 0, 280), np.arange(len(tt))], np.nan); n = ok.sum(1); p = np.nanmean(V[n > .8 * len(tt)], 1); o.append(p.std())
    return np.array(o)
for n, S in (("remainder", Z), ("record", Y)):
    for w in ((2, 84), (2, 43), (43, 84)): o = gather(S, *w); i = o.argmax(); print("%-9s %d to %d s: gathered best at %+.1f times the course (%.3f); at 0: %.3f, at 1: %.3f, at -1: %.3f" % (n, *w, (i - 20) / 10, o[i], o[20], o[30], o[10]))
print("MARK NOT MET: 0 is chosen for both sounds. The steady filter of RETIO, 100 to 700 Hz, outweighs what moves, so this form of the test cannot decide. No other form was tried.")
