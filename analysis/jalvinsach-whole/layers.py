"1b to 1e and 2.   PY -B analysis/jalvinsach-whole/layers.py > .../layers.txt"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from put_back2 import *
from scipy.optimize import least_squares
e = np.load("analysis/jalvinsach-whole/shifts.npz")["s"]; full = np.r_[0, e]; g = np.random.default_rng(7); known_row = (rows % 12 != 6) | (rows < 44)
bk = lambda Z, d=e: np.stack([np.roll(z, -k, 0) for z, k in zip(Z, d)]); any_ = lit[1:]; grey = (np.ptp(J, 2) < 8) & lit; dim = MID.any(2) & ~HIGH.any(2); bright = HIGH.any(2)
print("(i) THE STREAK"); n, w = bk(X[0] + X[1]), bk(X.sum(0)); py, px = [], []
for a in range(0, 240, 10):
    c = gf(n[a:a + 10].sum(0), 1); v = w[a:a + 10].sum(0); q = np.convolve(c, np.ones(30), "same") / np.maximum(np.convolve(v, np.ones(30), "same"), 1); lo, hi = 60, 330; k = lo + int(q[lo:hi].argmax()); py.append(a + 6.5); px.append(k + 1)
py, px = np.array(py), np.array(px, float); print("   row, column of its middle:", list(zip(py.tolist(), px.tolist())))
for dg in (1, 2): p = np.polyfit(py, px, dg); print(f"   {'line' if dg == 1 else 'parabola'}: middle columns off by {np.sqrt(np.mean((np.polyval(p, py) - px) ** 2)):.1f} pixels", np.round(p, 4))
F = lambda q: np.hypot(px - q[0], py - q[1]) - q[2]; q = min((least_squares(F, (x0, y0, 400), loss="soft_l1") for x0 in (-400, 0, 700) for y0 in (0, 125, 300, 600)), key=lambda z: z.cost); print(f"   circle: centre column {q.x[0]:.0f}, row {q.x[1]:.0f}, radius {q.x[2]:.0f}; off by {np.sqrt(np.mean(F(q.x) ** 2)):.1f} pixels")
print("   dots per 100 pixels by distance from the streak's middle (parabola), rows 40 to 250:"); mid = np.polyval(np.polyfit(py, px, 2), rows) - 1; dist = np.arange(1000)[None] - mid[:, None]; r = (rows >= 40)[:, None]
for a in range(-150, 200, 10): z = r & (dist >= a) & (dist < a + 10); print(f"      {a:+d}: {100*n[z].sum()/max(1,w[z].sum()):.1f}", end="")
print("\n(ii) SHARE OF DIM by distance from the streak, rows 40 to 250, before and after putting back")
for nm, d in (("before", 0 * e), ("after", e)):
    D1, B1 = bk(X[0], d), bk(X[1], d); print("  ", nm, " ".join(f"{a:+d}:{(D1[r&(dist>=a)&(dist<a+10)].sum()/max(1,(D1+B1)[r&(dist>=a)&(dist<a+10)].sum())):.2f}" for a in range(-60, 100, 10)))
print("(iii) DOES THE MASK COVER THE GRID?"); W1 = np.stack([np.roll(np.tile(H, 4), k)[700:1700] for k in s0]) == 1; z = np.zeros((27, 1000), bool); z[:, GRID] = 1; z[rows[:27] % 12 == 6] = 0
c = np.arange(1000) >= 260; print("   grid columns 260 on, rows 2 to 28: dots per 100 pixels under white marks %.1f, under black ones %.1f; other columns %.1f and %.1f" % tuple(100 * any_[:27][q].mean() for q in (z & c & W1[:27], z & c & ~W1[:27], (use[:27] >= 0) & c & ~GRID & W1[:27], c & ~GRID & ~W1[:27])))
for k in (5, 17, 29, 41): x = grey[k + 1]; print(f"   row {k+2}: {x.sum()} grey dots, on white marks {x[W1[k]].mean() / x.mean() * .529 if 0 else (x & W1[k]).sum()} at its shift {s0[k]}, {(x & (np.tile(H, 2)[:1000] == 1)).sum()} at no shift")
print("(iv) THE GRID: column, first and last row, dots a row inside, grey share")
def stretch(x, p1):
    p0 = max(x.mean() * .5, .03) if p1 is None else p1; h = max(.35, p0 + .1); s = np.where(x, np.log(h / .1), np.log((1 - h) / .9)); c = np.r_[0, np.cumsum(s)]; mn = np.minimum.accumulate(c); k = int((c - mn).argmax()); return int(c[:k + 1].argmin()), k, float((c - mn).max())
o = []
for x in sorted(np.flatnonzero(GRID).tolist() + LINES + [16, 148, 465]): a, b, v = stretch(any_[:, x], .1); o.append((x + 1, a + 2, b + 1, round(any_[a:b, x].mean(), 2), round(grey[1:][a:b, x].sum() / max(1, any_[a:b, x].sum()), 2), round(v))) if v > 8 else None
print("  ", o)
print("   rows with grey dots: row, first and last column, grey dots a column inside")
o = []
for k in range(249): a, b, v = stretch(grey[k + 1] & ~GRID, .02); o.append((k + 2, a + 1, b, round(grey[k + 1, a:b].mean(), 2), round(v))) if v > 8 else None
print("  ", o)
print("   ARE THE GRID COLUMNS ONE LINE REPEATED? dots of neighbouring grid columns, same row (columns 379 to 559, rows 50 to 250)"); Z = any_[48:][:, np.arange(378, 559, 12)].astype(float); Z = Z - Z.mean(0); C = lambda s: np.mean([np.corrcoef(np.roll(Z[:, i], s), Z[:, j])[0, 1] for i in range(16) for j in range(16) if i != j]); print("   likeness at the same row %.3f; at 60 other rows %.3f to %.3f" % (C(0), min(v := [C(s) for s in range(20, 80)]), max(v))); b = any_[48:][:, np.arange(378, 559, 12)]; print("   likeness of row r to r+1 on them %.3f, to r+50 %.3f" % tuple(np.nanmean([np.corrcoef(b[i], b[i + k])[0, 1] for i in range(150)]) for k in (1, 50)))
print("(1d) COLOURS"); C3 = LIT[1:]; u = (use > 0) & ~grey[1:]
Q = lambda f: sum(f(C3[y:y + 25, x:x + 25][u[y:y + 25, x:x + 25]]) for y in range(43, 243, 25) for x in range(0, 1000, 25))
for a, b, nm in ((0, 1, "red and green"), (0, 2, "red and blue"), (1, 2, "green and blue")): print(f"   {nm}: together {Q(lambda q: (q[:, a] & q[:, b]).sum())}, expected if independent {Q(lambda q: q[:, a].mean() * q[:, b].mean() * len(q)):.0f}")
print("   all three (grey dots included):", int((C3.all(2) & (use > 0))[43:].sum()), "; expected", round(sum(np.prod(C3[y:y + 25, x:x + 25][use[y:y + 25, x:x + 25] > 0].mean(0)) * 600 for y in range(43, 243, 25) for x in range(0, 1000, 25))))
print("(1e) LEVELS in dim dots: pixels of the dim area (30 to 100 columns left of the streak) with any colour HIGH:", int(bk(X[1])[r & (dist > -100) & (dist < -30)].sum()), "of", int(n[r & (dist > -100) & (dist < -30)].sum())); print("   middle of the values: dim %s, bright %s" % (np.median(J[MID]), np.median(J[HIGH])))
print("(2) DOES A LAYER HOLD A PICTURE?")
def judge2(N, V, nm):
    h, k = N.shape[0] // 10, 100; B = lambda q: q[:h * 10].reshape(h, 10, k, 10).sum((1, 3)); a, v = B(N), B(V); ok = v > 40; p = a[ok] / v[ok]; m = a[ok].sum() / v[ok].sum(); f = ((a[ok] - m * v[ok]) ** 2 / (v[ok] * m * (1 - m))).mean(); t = g.random(N.shape) < .5; h1 = B(N * t)[ok] / np.maximum(B(V * t)[ok], 1); h2 = B(N * ~t)[ok] / np.maximum(B(V * ~t)[ok], 1); print(f"   {nm}: variance over counting luck {f:.2f}, two halves of the dots alike {np.corrcoef(h1, h2)[0,1]:.2f}, blocks {ok.sum()}")
for nm, N, V in (("all dots, as they stand", X[0] + X[1], X.sum(0)), ("all dots, rows put back", n, w)):
    judge2(N, V, nm); far = dist > 110; judge2(N * far, V * far, nm + ", right of the streak and its dark sides"); far = dist < -70; judge2(N * far, V * far, nm + ", left of it")
