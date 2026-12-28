"Change 7: GOLDEN's strip, one offset for all odd rows.   PY -B analysis/moved-rows/strip.py > .../strip.txt"
import sys; sys.path.insert(0, "analysis/moved-rows")
from engine import *; from pictures import load
a = load()["GOLDEN strip, first"]; z, m = prepare(a); r = np.arange(93)
for nm, wide in (("left half", slice(0, 384)), ("right half", slice(384, 769)), ("whole", slice(0, 769))):
    q = np.zeros(769, np.float32); q[wide] = 1; best = []
    A = Side(z, m, q, 4., 1.5, 60)
    for sl in np.arange(0, 4.01, .25):
        for c in range(-60, 61): j = A.judge(np.round(sl * (r - 46)).astype(int) + c * (r % 2)); best.append((like(j), sl, c))
    L = {}; [L.__setitem__(c, max(L.get(c, (-9, 0)), (l, float(s)))) for l, s, c in best]; o = sorted(L, key=L.get)[::-1]; print(nm, "| best offsets of the odd rows:", ", ".join(f"{c} ({L[c][0]:.3f}, slant {L[c][1]})" for c in o[:8]), f"| at 0: {L[0][0]:.3f}, slant {L[0][1]}")
lit = a.max(2) >= 200; kn = a[..., 0] >= 0
for c in range(3): print("colour", "red green blue".split()[c], "mean level even rows, even columns %.0f, odd columns %.0f; odd rows, even columns %.0f" % tuple(a[y::2, x::2, c][a[y::2, x::2, 0] >= 0].mean() for y, x in ((0, 0), (0, 1), (1, 0))))
print("share of bright pixels: even rows, even columns %.3f, odd columns %.3f; odd rows, even columns %.3f" % (lit[::2, ::2].mean(), lit[::2, 1::2].mean(), lit[1::2, ::2].mean()))
