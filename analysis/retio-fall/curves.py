"""curves.py > curves.txt : step 5. Simple curves laid through the known blocks of course.tsv, weighted by their errors (at least 0.1 semitone)."""
import numpy as np; from scipy.optimize import least_squares
A = np.genfromtxt("analysis/retio-fall/course.tsv", names=True)
def go(t, p, e, name):
    e = np.maximum(e, .1); u = t / 100; n = len(t); st = lambda h: -12 * np.log2(np.maximum(h, 1e-6)); a0 = p[np.argmin(np.abs(t - 100))]; C = {}
    C["straight in semitones (constant rate of fall)"] = (lambda q: q[0] + q[1] * u, [[a0, 15]])
    C["straight in Hz"] = (lambda q: q[0] + st(1 - q[1] * u), [[a0, .3], [a0, .45]])
    C["straight in 1/Hz"] = (lambda q: q[0] - st(1 / (1 + q[1] * u)) * -1, [[a0, 1.], [a0, 3.]])
    C["straight in 1/Hz squared (stretch straight in the source's time)"] = (lambda q: q[0] + st((1 + abs(q[1]) * u) ** -.5), [[a0, 3], [a0, 20]])
    C["straight in Hz squared"] = (lambda q: q[0] + st(np.maximum(1 - q[1] * u, 1e-9) ** .5), [[a0, .4], [a0, .47]])
    C["parabola in semitones"] = (lambda q: q[0] + q[1] * u + q[2] * u ** 2, [[a0, 10, 2]])
    C["power: Hz = (1 - t/T)^n"] = (lambda q: q[0] + q[1] * st(np.maximum(1 - u / q[2], 1e-9)), [[a0, 3, 4], [a0, 1, 2.5]])
    C["exponential toward a level in Hz"] = (lambda q: q[0] + st(np.exp(-q[1] * u) - q[2]), [[a0, 1, .02], [a0, .8, -.05]])
    C["half cosine in semitones, from 0 s (added later)"] = (lambda q: q[0] - q[1] * np.cos(u / q[2]), [[a0, 25, 1.6], [a0, 20, 1.2]])
    C["logistic in Hz (added later)"] = (lambda q: q[0] + 12 / np.log(2) * np.logaddexp(0, (u - q[1]) / q[2]), [[a0 - 10, .5, .6], [a0 - 10, .7, .5]])
    C["cubic in semitones"] = (lambda q: q[0] + q[1] * u + q[2] * u ** 2 + q[3] * u ** 3, [[a0, 10, 2, 0]])
    print("\n%s: %d blocks, %.0f to %.0f s" % (name, n, t[0], t[-1])); o = []
    for k, (fn, S) in C.items():
        r = min((least_squares(lambda q: (fn(q) - p) / e, s, loss="linear") for s in S), key=lambda r: r.cost); d = fn(r.x) - p; m = len(r.x); o.append((2 * r.cost + m * np.log(n), k, 2 * r.cost / max(n - m, 1), np.sqrt((d ** 2).mean()), np.abs(d).max(), r.x))
    b = min(o)[0]
    for v in sorted(o, key=lambda v: v[0]): print("  BIC +%6.1f  chi2/df %6.2f  scatter %.2f st, largest %.2f  %s  [%s]" % (v[0] - b, *v[2:5], v[1], " ".join("%.4g" % x for x in v[5])))
for tag in ("", "_filter_only"):
    k = A["known" + tag] > 0; t, p, e = A["middle_s"], A["fallen_semitones" if not tag else "fallen_filter_only"], A["error" + tag]
    for n, w in (("whole", k), ("notes, from 96 s", k & (t >= 96)), ("before the notes, to 96 s", k & (t < 96))):
        if w.sum() > 5: go(t[w], p[w], e[w], ("after the mask" if not tag else "after the filter only") + ", " + n)
