"""python width.py : how alike pixels one row apart are, for every row length from 100 to 1,600 (correlation of brightness), before and after the repeated frames are taken out."""
import numpy as np; from scipy.fft import rfft, irfft, next_fast_len
a = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(-1, 3).astype(float).mean(1); b = a[np.arange(len(a)) % 15 != 8]
for nm, x in (("as saved", a), ("without the repeats", b)):
    x = x - x.mean(); n = next_fast_len(len(x) + 1700); c = irfft(np.abs(rfft(x, n)) ** 2, n)[:1601] / (x @ x); o = [int(k) for k in np.argsort(-c[100:])[:60] + 100]; w = o[0]; far = max((c[k], k) for k in range(100, 1601) if min(k % w, w - k % w) > 5)
    print(nm, len(x), "frames | best row length", w, "%.3f" % c[w], "| one off: %.3f %.3f" % (c[w - 1], c[w + 1]), "| best that is not near a multiple of it: %d at %.3f" % (far[1], far[0]))
