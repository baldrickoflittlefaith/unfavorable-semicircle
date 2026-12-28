"""gap7.py : the short loop at the end of CLEAN's right channel, read from its END edge: loop of n values at n x 83.333 a second, followed by silence (byte 128); start and all n values free"""
from short7 import *
from scipy.interpolate import interp1d
u = np.arange((2 * LAG + 1) * PH) / PH - LAG; ker = interp1d(u, P[:, :-1].T.reshape(-1), bounds_error=False, fill_value=0.)
def run(x, end, n, lens=.012, after=.003):
    r = n * 1000 / 12.; t = np.arange(int((end - lens) * FS), int((end + after) * FS)) / FS; y = x[t_ := (t * FS).round().astype(int)]; out = []
    for e in np.arange(-1.2, 1.21, .05):                                     # last value stands e values from the end of the sound
        tl = end + e / r; K = LAG; A = np.zeros((len(t), n)); c = P[0, -1]
        for k in range(LAG + int(lens * r) + 2): A[:, (-k) % n] += ker((t - (tl - k / r)) * r)
        s = np.zeros(len(t))
        for k in range(1, LAG): s += ker((t - (tl + k / r)) * r)
        z = y + 128 - c - 128 * s; w = t < end; v, *_ = np.linalg.lstsq(A[w], z[w], rcond=None); m = A @ v - z; out.append((np.sqrt((m[w]**2).mean()), round(e, 2), v))
    return sorted(out, key=lambda q: q[0])
if __name__ == "__main__":
    for nn, kd in ((0, "webm"), (1, "webm"), (0, "mp4")):
        x = left(video(nn, kd), 997.3, 998.2, 1); end = (np.flatnonzero(abs(x) > (.6 if kd == "webm" else 3))[-1] + 1) / FS; print("CLEAN %d %s end %.4f" % (nn, kd, 997.3 + end))
        for n in (3, 4, 6):
            o = run(x, end, n); loc = [q for i, q in enumerate(o) if all(abs(q[1] - p[1]) > .2 for p in o[:i])][:3]
            for m, e, v in loc: print("  %d values at %.1f a second: misfit %.2f, last value %+.2f from the end; the last %d values: %s" % (n, n * 1000 / 12, m, e, n, " ".join("%.1f" % v[(k + 1) % n] for k in range(n))))
    print("words given, 250 a second, best end place and last letter:")
    for nn, kd in ((0, "webm"), (1, "webm"), (0, "mp4")):
        x = left(video(nn, kd), 997.3, 998.2, 1); end = (np.flatnonzero(abs(x) > (.6 if kd == "webm" else 3))[-1] + 1) / FS; res = []
        r = 250.; t = np.arange(int((end - .012) * FS), int(end * FS)) / FS; y = x[(t * FS).round().astype(int)] + 128
        for w in ("GAP", "AGP", "@IO", "@OI"):
            b = []
            for e in np.arange(-1.6, 1.61, .05):
                tl = end + e / r; s = P[0, -1] + 128 * sum(ker((t - (tl + k / r)) * r) for k in range(1, LAG))
                for z in range(3): m = s + sum(ord(w[(z - k) % 3]) * ker((t - (tl - k / r)) * r) for k in range(LAG + 5)) - y; b.append((np.sqrt((m**2).mean()), round(e, 2), w[(z + 1) % 3:] + w[:(z + 1) % 3]))
            res.append((w, *min(b)))
        print("  CLEAN %d %s:" % (nn, kd), "; ".join("%s %.2f (last three %s, %+.2f)" % (w, m, z, e) for w, m, e, z in res))
