"""UPRIGHT itself. python -B real.py RAR WORK > real.txt ; after the films. Marks: CHECKS.txt."""
from lib2 import *
WAY = ("fixed", "running"); nm = lambda u: f"{('alone', 'times')[u[0]]} {WAY[u[1]]} {u[2] + 1}"; O = {}
for c in ("WebM", "MP4"):
    r = [q[keep] for q in z[c + "_R"]]; E, u, g, s = search(*r); O[c] = (E, u); w = E[1:]; lim = w.max()
    print(f"{c}: best on the first half: {nm(u)} (explains {s:.3f} there); E on the second half {E[0]:.3f}; wrong searches highest {lim:.3f}, middle {np.median(w):.3f}, {(w >= E[0]).sum()} of 100 as high or higher; by kind: off the path {w[:36].max():.3f}, turned {w[36:43].max():.3f}, cells shuffled {w[43:71].max():.3f}, blocks shuffled {w[71:].max():.3f}")
    r1, r2 = clean(r[0]), clean(r[1])
    for f in (0, 1): d = [max((co(C[0, f, i], q), i + 1) for i in range(86)) for q in (r1, r2)]; x = [max(co(C[j, f, i], q) for j in range(1, 101) for i in range(0, 86)) for q in (r1, r2)]; print(f"   described only, {('alone', 'times')[f]}: highest likeness in the first half {d[0][0]:.3f} at displacement {d[0][1]}, in the second {d[1][0]:.3f} at {d[1][1]}; wrong ones up to {x[0]:.3f}, {x[1]:.3f}")
a, b = O["WebM"], O["MP4"]; ag = same(a[1], b[1]); print(f"the copies name the same displacement: {ag}; FOUND: {all(q[0][0] > q[0][1:].max() for q in O.values()) and ag}")
