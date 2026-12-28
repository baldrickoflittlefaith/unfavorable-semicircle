"""read.py DIR : values of HULL in its parts, with the rule of zeros. -> DIR/hull_values.npz. Run: PYTHON -B read.py DIR"""
import sys; from solver import *
def whole(x, a, b, R, p, n=240, hop=120, per=4, zero=2., **o):
    """a, b seconds; p start in values after a. Values from a to b on one grid; misfit of each."""
    N = int((b-a)*R)-n-2; k = np.arange(0, N, hop); v = np.zeros(N+n); m = np.zeros(N+n)
    for j in range(0, len(k), 64):
        q = k[j:j+64]; w, e = solve(cuts(x, a+(q+p)/R, R, n, per), n, per, iters=1200, zero=zero, **o); w = w.cpu().numpy(); e = e.cpu().numpy()
        for i, c in enumerate(q): s = 0 if c == 0 else (n-hop)//2; v[c+s:c+n] = w[i, s:]; m[c+s:c+n] = e[i]
    return v, m
if __name__ == "__main__":
    x = np.load(sys.argv[1]+"/hull.npy"); o = {}
    for a, b, R in ((.75, 12.12, 1829.70), (12.13, 15.9, 3659.44), (15.9, 20.33, 3659.44)):
        t = np.linspace(a, b-.15, 50); best = min((np.median(starts(x, a+np.round((t-a)*r)/r, r, 200, per=3), 0).min(), r) for r in np.arange(R-.1, R+.11, .02)); E = np.median(starts(x, a+np.round((t-a)*best[1])/best[1], best[1], 200, per=3), 0); p = E.argmin()/20; v, m = whole(x, a, b, best[1], p, per=4 if R > 2000 else 6); o["v%d" % (a*100)] = v; print("%.2f to %.2f s: rate %.2f start %.2f, misfit without zeros %.2f, with %.2f; under 2: %.0f%%; over 250: %.1f%%; values %d" % (a, b, best[1], p, best[0], np.median(m), 100*(v < 2).mean(), 100*(v > 250).mean(), len(v)))
    np.savez(sys.argv[1]+"/hull_values.npz", **o)
