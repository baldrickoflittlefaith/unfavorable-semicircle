"""gain_broad.py DIR : c (0 = volume 1) of lone peaks along BROAD, as in gain.py. Run: PYTHON -B gain_broad.py DIR"""
import sys, numpy as np; X = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); FS = 44100; S = FS/4419.19; h = lambda d: np.interp(np.abs(d), np.arange(0, 1.13, .125), [1, .98, .92, .82, .70, .55, .40, .25, .11, .02]); q = int(3*S); C = np.arange(-60, 400, 4.)
for t in range(0, 3200, 50):
    x = np.asarray(X[t*FS:(t+20)*FS])/128.+128; o = []; lo = np.maximum(x, 0); pk = np.flatnonzero((x[q:-q] > 45) & (x[q:-q] < 240) & (x[q:-q] >= x[q-1:-q-1]) & (x[q:-q] > x[q+1:-q+1]))+q
    for i in pk:
        w = x[i-q:i+q+1]; e = int(1.6*S)
        if np.abs(w[:q-e]).max() < 25 and np.abs(w[q+e+1:]).max() < 25 and w.argmax() == q:
            c2 = np.polyfit(np.arange(-2, 3), w[q-2:q+3], 2); d0 = -c2[1]/2/c2[0]; w0 = np.polyval(c2, d0); d = (np.arange(-9, 10)-d0)/S; y = w[q-9:q+10]; m = [np.mean((np.maximum((w0+c)*h(d)-c, 0)-np.maximum(y, 0))**2) for c in C]; k = int(np.argmin(m)); o.append((C[k], m[k]**.5))
        if len(o) > 400: break
    if len(o) >= 8: o = np.array(o); print("%d:%.0f(%d)" % (t, np.median(o[:, 0]), len(o)), end="  ")
print("\nform: second:c (peaks); HULL gave 0 to 4 at volume 1, 100 at 1.8 times, 235 at 2.85 times")
