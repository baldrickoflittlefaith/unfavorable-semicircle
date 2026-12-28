"""loop_tones.py : parts B1 and B2. Constant and tones of the loop from its middle; what is left at the edges."""
from base import *; import numpy as np
from lib import left, video, FS
from scipy.optimize import minimize_scalar
def tones(t, y, T, K=3):
    A = np.c_[np.ones(len(t)), *[f(2 * np.pi * k * t / T) for k in range(1, K + 1) for f in (np.cos, np.sin)]]; c, *_ = np.linalg.lstsq(A, y, rcond=None); return c, y - A @ c, A
def loop(n, kind): return left(video(n, kind), 997.3, 998.2, 1)
def middle(y, a, b, m=.06):
    t = np.arange(len(y)) / FS; w = (t > a + m) & (t < b - m); T = minimize_scalar(lambda T: (tones(t[w], y[w], T)[1]**2).sum(), bounds=(.0119, .0121), method="bounded", options=dict(xatol=1e-9)).x; c, r, _ = tones(t[w], y[w], T); return t, w, T, c, r
if __name__ == "__main__":
    for n, kind in ((0, "webm"), (0, "rar"), (1, "webm"), (1, "rar")):
        y = loop(n, kind); a, b = .2795, (np.flatnonzero(abs(y) > 3)[-1] + 1) / FS; t, w, T, c, r = middle(y, a, b); s = [tones(t[w][k], y[w][k], T)[0] for k in np.array_split(np.arange(w.sum()), 6)]; e = np.std(s, 0, ddof=1) / np.sqrt(6)
        print("CLEAN %d %-4s loop %.4f to %.4f s, round %.6f ms (%.4f rounds); constant %.2f +- %.2f; what is left in the middle %.2f" % (n, kind, 997.3 + a, 997.3 + b, T * 1e3, (b - a) / T, c[0] + 128, e[0], r.std()))
        for k in (1, 2, 3): h = np.hypot(*c[2*k-1:2*k+1]); d = np.hypot(*e[2*k-1:2*k+1]); print("   tone %6.2f Hz: height %.3f +- %.3f%s" % (k / T, h, d, "  PRESENT" if h > 4 * d and h > .35 else ""))
        A = tones(t, y, T)[2]; q = y - A @ c
        for nm, x0, sg in (("start", a, 1), ("end", b, -1)): print("   %s, left over in steps of 2 thousandths going inwards:" % nm, " ".join("%.2f" % np.sqrt((q[(sg * (t - x0) >= i / 500) & (sg * (t - x0) < (i + 1) / 500)]**2).mean()) for i in range(20)))
