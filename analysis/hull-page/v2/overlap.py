"""overlap.py : test C of CHECKS.txt. Run from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/hull-page/v2/overlap.py"""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open("analysis/hull-page/v2/second_piece.py").read())
s = np.maximum(noise("fa8ce465"), -.17); at = lambda t: np.interp(t*FS, np.arange(len(x)), x)
for name, t0, i0 in (("first piece", t1, i1), ("second piece", t2, i2)):
    k = np.arange(int(np.ceil((12.20-t0)*R)), int((15.85-t0)*R)); h = np.clip(at(t0+k/R), -1, .3); r = slide(s, h); i = int(r.argmax()); far = np.r_[r[:max(0, i-200)], r[i+201:]].max(); print("0:12.20 to 0:15.85 at the ticks of the %s: best %.3f at %d, next %.3f; it would go on at %d" % (name, r[i], i, far, i0+k[0]))
    m = []
    for a in np.arange(11, 17.01, .25):
        k = np.arange(int(np.ceil((a-t0)*R)), int((a+.25-t0)*R)); q = i0+k[0]; h = np.clip(at(t0+k/R), -1, .3); m.append("%.2f: %.2f" % (a, np.corrcoef(h, s[q:q+len(k)])[0, 1]))
    print("  likeness at its own place, by quarter seconds:", ", ".join(m))
