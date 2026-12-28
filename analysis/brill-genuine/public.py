"""What the public rows show, and the choice of the threshold on rows 0 to 159.  python3 -B analysis/brill-genuine/public.py > analysis/brill-genuine/public.txt"""
import sys; sys.path.insert(0, "analysis/brill-genuine")
from lib import *
(B, kB), (L, kL), (N, kN) = public(); X = N.copy(); k = kN.copy(); X[:50][kL] = L[kL]; k[:50] |= kL; P = posted(); m = X.max(2)
def vsteps(ax):
    a, b = (m[:, :-1], m[:, 1:]) if ax else (m[:-1], m[1:]); q = (k[:, :-1] & k[:, 1:]) if ax else (k[:-1] & k[1:]); o = 0 if ax else 1
    return ((np.abs(a - b) > 6) & q).sum(o) / np.maximum(q.sum(o), 1)
c, r = vsteps(1), vsteps(0); print("pixels shown by BRINE and the long BRILL 49999 (used here; the short BRILL videos left out)", k.sum(), "of 160,000")
fs = np.arange(.2250, .2285, 1e-5); z = [wave(c, f)[0] for f in fs]; f = fs[int(np.argmax(z))]; print("VIDEOS, columns: best frequency %.5f = period %.4f, z %.1f" % (f, 1 / f, max(z)))
a, b = wave(c[:500], f), wave(c[500:], f, 500); print("  left half %.1f / %.0f degrees, right half %.1f / %.0f degrees" % (*a, *b), "-> correction of the frequency %.6f" % (turn(b[1], a[1]) / 360 / 500))
print("  phase of columns %.0f, rows %.1f / %.0f" % (wave(c, f)[1], *wave(r, f))); print("  steps after even and odd places: columns %.3f %.3f, rows %.3f %.3f" % (c[::2].mean(), c[1::2].mean(), r[::2].mean(), r[1::2].mean()))
top = X.copy(); top[~k] = P[:160][~k]
print("THE COPY OF 2022, rows 0 to 159; K1 = videos with gaps filled from the copy, saved as JPEG")
for T in (4, 6, 8, 10, 12, 15, 20, 30):
    o = []
    for x in (P[:160], jpeg(top)):
        for ax in (1, 0): v = steps(luma(x), ax, T); o.append("%.1f/%.0f pairs %+.1f" % (*wave(v, f), wave(v, .5)[0] * np.sign(v[1::2].mean() - v[::2].mean())))
    print("  threshold %2d | copy: columns %s, rows %s | K1: columns %s, rows %s" % (T, *o))
