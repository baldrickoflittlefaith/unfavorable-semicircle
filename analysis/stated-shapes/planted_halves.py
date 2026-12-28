"""How often do two halves of a picture with a planted spiral give the same center and lead? The same 40 pictures as planted.py.
python3 -B analysis/stated-shapes/planted_halves.py SCRATCH spiral CONTRAST"""
import sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from planted import *
def same(p, q): return np.hypot(p[3] - q[3], p[4] - q[4]) <= 20 and p[1] == q[1] and p[2] * q[2] > 0 and abs(np.log(p[2] / q[2])) <= np.log(1.05)
f, F, H = [field(a, 50) for a in P], [field(a, 100) for a in P], {}
for ax in (0, 1):
    for lo in (True, False):
        m, m2 = ((places(n)[ax] < 500) == lo for n in (50, 100)); H[ax, lo] = [r["spiral"] for r in search_fields([(w * m, u) for w, u in f], [(w * m2, u) for w, u in F])]
D = np.array([[np.hypot(p[3] - q[3], p[4] - q[4]) for p, q in zip(H[ax, True], H[ax, False])] for ax in (0, 1)]); M = np.array([[same(p, q) for p, q in zip(H[ax, True], H[ax, False])] for ax in (0, 1)]); near = D.min(0)
print("contrast", C, "| mark 1 and center found: %d of 40, of these mark 2 also: %d" % (ok.sum(), (ok & M.any(0)).sum()), "| of the found: centers of the halves within 20 pixels %d, within 100 %d; middle distance %.0f, highest tenth %.0f pixels (the nearer of the two divisions)" % ((near[ok] <= 20).sum(), (near[ok] <= 100).sum(), np.median(near[ok]), np.quantile(near[ok], .9)))
