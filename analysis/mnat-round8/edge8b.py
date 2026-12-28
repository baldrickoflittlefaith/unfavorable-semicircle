"""edge8b.py : the same question with 60 thousandths at each edge (CHECKS.txt)"""
from edge8 import *
V = {"0webm": (.9957, .32), "1webm": (.9954, .34), "0mp4": (.9940, .48)}; L = .060
def fits(ker, x, n, a, b, e, free, g):
    r = n / .012; N = 35 * n; best = None
    t, y = seg(x, a, a + L, 0) if e == 0 else seg(x, b - L, b, 0); y = (y - g[1]) / g[0]
    idx = np.arange(N) % n
    if free: idx[:free] = n + np.arange(free) if e == 0 else idx[:free]
    if free and e: idx[-free:] = n + np.arange(free)
    for s in np.arange(-1.5, 1.51, .05):
        A = design(ker, t, a + s / r if e == 0 else b + s / r - (N - 1) / r, r, N, idx, n + free); v, *_ = np.linalg.lstsq(A, y, rcond=None); m = np.sqrt(((A @ v - y) ** 2).mean())
        if best is None or m < best[0]: best = (m, s, v + 128)
    return best
if __name__ == "__main__":
    for nn, kd in ((0, "webm"), (0, "mp4"), (1, "webm")):
        tag = "%d%s" % (nn, kd); ker = kern(tag); y = left(video(nn, kd), 997.3, 998.2, 1); a, b = .2795, edges(y)[1]; g = V[tag]; print("CLEAN", nn, kd)
        for free in (0, 4):
            for e in (0, 1):
                R = {n: fits(ker, y, n, a, b, e, free, g) for n in (3, 4, 5, 6)}; o = sorted(R, key=lambda n: R[n][0]); print("  %s, %s: best %d, next %.2f times worse;" % ("M2" if free else "M1", "end" if e else "start", o[0], R[o[1]][0] / R[o[0]][0]), "; ".join("%d: %.2f at %+.2f (%s | edge %s)" % (n, R[n][0], R[n][1], " ".join("%.1f" % v for v in R[n][2][:n]), " ".join("%.1f" % v for v in R[n][2][n:])) for n in (3, 4, 5, 6)), flush=True)
        if tag == "0webm":
            rng = np.random.default_rng(9); t = np.arange(len(y)) / FS; ed = (t > a - .001) & (t < a + L + .002)
            for free in (0, 4):
                for n in (3, 4):
                    c = []
                    for _ in range(40):
                        r = n / .012; N = 35 * n; idx = np.arange(N) % n; v = rng.integers(48, 123, n + free) - 128.
                        if free: idx[:free] = n + np.arange(free)
                        z = np.zeros(len(y)); z[ed] = g[0] * (design(ker, t[ed], a + rng.uniform(-.5, .5) / r, r, N, idx, n + free) @ v) + g[1] + rng.normal(0, .65, ed.sum()); R = {m: fits(ker, z, m, a, b, 0, free, g)[0] for m in (3, 4, 5, 6)}; o = sorted(R, key=R.get); c.append(o[0] == n and R[o[1]] > 1.5 * R[o[0]])
                    print("  planted, %s, %d values: recognised %d of 40" % ("M2" if free else "M1", n, sum(c)), flush=True)
