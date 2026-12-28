"""look.py : place of the list, start, volume, constant and edge of the pulse, from the known list only (1b, 1c). The model is cut off at height 0."""
from base import *
from scipy.optimize import least_squares
def lay(x, m, t0, a, rowsel=None, start=(1., 0., 0.)):
    """m: model heights for values a .. a+len(m)-1. Fits shift (samples), volume, constant. -> misfit, t0, volume, constant, difference"""
    b = a + len(m); sel = np.ones(len(m), bool) if rowsel is None else rowsel
    def r(q): return (np.maximum(q[0] * m + q[1], 0) - np.maximum(wave(x, t0 + q[2], a, b), 0))
    s = least_squares(lambda q: r(q)[sel].ravel(), start, x_scale=(.01, 1, 5)).x; e = r(s); return float(np.sqrt((e[sel] ** 2).mean())), t0 + s[2], s[0], s[1], e
def lines(l):
    """the list moved by l lines: values -T0 .. of a text whose list begins l lines later"""
    return np.r_[np.full(LAG, 128.), np.tile([71., 82, 69, 69, 84], NR + 4)[-(T0 - 2 + 3 * l):], [13, 10], LIST, np.full(LAG, 128.)]
if __name__ == "__main__":
    for c in COPIES:
        x = sound(*c); g0 = PLACE[c[1]]; r = []
        for l in range(-5, 6):
            m = model(np.r_[np.full(LAG, 128.), LIST, np.full(LAG, 128.)], P7)[6:NL - 6]
            e = lay(x, m, g0 + 3 * D * l, 6); r.append((round(e[0], 2), l, round(e[1] - g0 - 3 * D * l, 1), round(e[2], 3), round(e[3], 2)))
        r.sort(); print("CLEAN %d %-4s place of the list (misfit, lines moved, shift in samples, volume, constant):" % c, *["(%.2f %+d %+.1f %.3f %+.2f)" % t for t in r[:3]])
        v = text(); q = []
        for nm, Q in [("round 7", P7)] + [("%.2f" % k, ideal(k)) for k in np.arange(.88, 1.001, .01)]:
            m = model(v, Q)[T0 + 3:T0 + NL - 3]; E = []
            for b in range(0, len(m), 5):
                out = np.zeros(len(m), bool); out[b:b + 5] = True; far = ~out; e = lay(x, m, g0, 3, far); E.append((e[4][out] ** 2).ravel())
            q.append((float(np.sqrt(np.concatenate(E).mean())), nm))
        print("     pulse, misfit on blocks left out:", *["%s %.3f" % (n, e) for e, n in sorted(q)[:4]], "| round 7: %.3f" % q[0][0], flush=True)
