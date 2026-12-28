"""The lead of test 3b with 100,000 orders and, as neighbours, the same row's other windows.   python -B lead.py OUT"""
import sys; out = sys.argv[1]; sys.argv = ["x", "13", "13", "lead-tmp.txt"]; import rows_cpu as R, numpy as np
f = open(R.D / out, "w"); q = R.S["0"]["S02"]; T = np.array([x[0] for x in q]); Q = np.array([x[1] for x in q]); lo = -68.; h = np.zeros((25, int((T.max() - lo) / .05) + 4), np.int32)
for s in (0, 40, 80, 100, 110, 120, 130, 140):
    w = [(t - s, x) for t, x in R.S["16"]["S05"] if s <= t < s + 40]
    if len(w) < 10: continue
    t, p = np.array([x[0] for x in w]), np.array([x[1] for x in w]); v = R.best(t, p, T, Q, R.F, h, lo); m = R.null(t, p, T, Q, h, lo, 100000 if s == 120 else 1000); print("from %d s: %d of %d, x%.3f, step %+d, at %.1f s; as good %.6f, highest %d" % (s, v[0], len(w), *v[1:], (m >= v[0]).mean(), m.max()), file=f, flush=True)
    if s == 120: b = [(round(a, 2), int(x), min(((abs(v[3] + v[1] * a - u), round(float(u), 2)) for u, y in zip(T, Q) if y == x + v[2]), default=(9, 0))) for a, x in w]; print("   notes in common (time in the window, pitch, place in 0):", [(a, x, c[1]) for a, x, c in b if c[0] < .08], file=f)
