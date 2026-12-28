"""python -B slant.py > slant.txt : change 13 of CHECKS.txt."""
from lib import *
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import layers
from layers import *
R = [(d, -d) for d in range(1, 7)]; Fa = [(d, d) for d in range(1, 7)]                 # down and to the left = the streak that rises to the right
def both(m, ok): a, b = near(m, ok, R), near(m, ok, Fa); return a, b, float((a - b)[:4].sum())
def still(s): g = np.zeros((100, 100, 3)); o = np.zeros((100, 100), bool); g[yy, xx] = s; o[yy, xx] = True; q = [(3 * d, -3 * d) for d in range(1, 5)]; t = [(3 * d, 3 * d) for d in range(1, 5)]; return float((near(g, o, q) - near(g, o, t)).sum())
for tag, X in (("copy in use", A), ("reupload", C)):
    s, M, cnt = blend.fit(X, 1, 0, np.arange(N)); m, ok = crop(M, cnt); a, b, d = both(m, ok); print(tag, "rising", a.round(3).tolist(), "falling", b.round(3).tolist(), f"| rising less falling: moving layer {d:.3f}, still layer {still(s):.3f}", flush=True)
r = []
for i in range(20): x, _ = made(26, vals); s, M, cnt = blend.fit(x, 1, 0, np.arange(N)); m, ok = crop(M, cnt); r.append((both(m, ok)[2], still(s)))
r = np.array(r); print("20 made videos: moving layer", r[:, 0].min().round(3), "to", r[:, 0].max().round(3), "; still layer", r[:, 1].min().round(3), "to", r[:, 1].max().round(3))
