"""gain.py DIR : was HULL made louder in its late parts? For each lone peak w(d) = (w0+c) h(d) - c; c by least squares. Run: PYTHON -B gain.py DIR"""
import sys, numpy as np; x = np.load(sys.argv[1]+"/hull.npy")/128.+128; FS = 44100; S = FS/1829.725; h = lambda d: np.interp(np.abs(d), np.arange(0, 1.13, .125), [1, .98, .92, .82, .70, .55, .40, .25, .11, .02])
o = []; q = int(3*S); i = int(.8*FS)
while i < len(x)-q:
    if x[i] > 45 and x[i] < 240 and x[i] == x[i-12:i+13].max():
        w = x[i-q:i+q+1]
        if max(np.abs(w[:q-int(1.6*S)]).max(), np.abs(w[q+int(1.6*S)+1:]).max()) < 25:
            c2 = np.polyfit(np.arange(-6, 7), w[q-6:q+7], 2); d0 = -c2[1]/2/c2[0]
            if abs(d0) < 5:
                w0 = np.polyval(c2, d0); d = (np.arange(-20, 21)-d0)/S; y = w[q-20:q+21]; C = np.arange(-60, 400, 4.); e = [np.mean((np.maximum((w0+c)*h(d)-c, 0)-np.maximum(y, 0))**2) for c in C]; o.append((i/FS, w0, C[int(np.argmin(e))], min(e)**.5))
        i += q//2
    i += 1
o = np.array(o)
for a, b in ((.8, 6), (6, 12.1), (12.13, 13.5), (13.5, 15.9), (15.9, 17), (17, 18.2), (18.2, 19.3), (19.3, 20.3)):
    m = (o[:, 0] >= a) & (o[:, 0] < b); lo = m & (o[:, 1] < 110); hi = m & (o[:, 1] >= 160); print("%.1f to %.1f s: %d peaks, c median %.0f (quarter to three quarters %.0f to %.0f); peaks under 110: %.0f (%d), over 160: %.0f (%d); gain 1+c/128 = %.2f; misfit %.1f" % (a, b, m.sum(), np.median(o[m, 2]), *np.percentile(o[m, 2], [25, 75]), np.median(o[lo, 2]) if lo.any() else -1, lo.sum(), np.median(o[hi, 2]) if hi.any() else -1, hi.sum(), 1+np.median(o[m, 2])/128, np.median(o[m, 3])))
