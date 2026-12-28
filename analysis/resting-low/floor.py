"""floor.py : is the wave made of values from 0 to 255 on a grid? Run: PYTHON -B floor.py NAME RATE START PIECES [VALUES]"""
import sys; from lib import *
CUT = .9545
def bounded(A, y, top=255., pull=.03):
    """Least squares for values from 0 to top, by a primal-dual active set (exact at its end)."""
    H = A.T@A+pull**2*np.eye(A.shape[1]); b = A.T@y; v = np.zeros(len(b)); st = np.zeros(len(b), int); g = np.zeros(len(b))
    for i in range(60):
        F = st == 0; v = np.where(st > 0, top, 0.); 
        if F.any(): v[F] = np.linalg.solve(H[np.ix_(F, F)], b[F]-H[np.ix_(F, ~F)]@v[~F])
        g = H@v-b; new = np.where(F, np.where(v < 0, -1, np.where(v > top, 1, 0)), np.where((st < 0) & (g < 0) | (st > 0) & (g > 0), 0, st))
        if (new == st).all(): break
        st = new
    return np.clip(v, 0, top)
def fit(x, t, R, p, n=60, per=5, W=14):
    """x in bytes. n values from second t (start p of a value); misfit in bytes over the middle."""
    u = (np.arange(n*per)+.5)/per; s = (t+u/R)*FS; h = s.astype(int); g = s-h; y = x[h]*(1-g)+x[h+1]*g; k = np.arange(-W, n+W); d = u[:, None]-(k[None]+p); A = np.sinc(CUT*d)*CUT*np.cos(np.pi*np.clip(d/(2*W+4), -.5, .5))**2
    lo = y < .8; hi = y > 254.2; use = ~(lo | hi); 
    for _ in range(4):
        v = bounded(A[use], y[use]); m = A@v; new = ~(lo | hi) | (lo & (m > 1)) | (hi & (m < 254))
        if (new == use).all(): break
        use = new
    e = np.where(lo, np.maximum(m-1, 0), np.where(hi, np.minimum(m-254, 0), m-y)); return np.sqrt((e**2).mean()), v[W:W+n]
def scan(x, R, t0, pieces, n=60, starts=8):
    """misfit by start for neighbouring pieces; start counted on one grid from second t0"""
    o = []
    for j in range(pieces):
        o.append([fit(x, t0+j*n/R, R, p, n)[0] for p in np.arange(starts)/starts])
    return np.array(o)
def report(nm, x, R, t0, pieces, n=60):
    for q in (1, 1.02, .98):
        E = scan(x, R*q, t0, pieces, n); m = np.median(E, 0); b = E.argmin(1)/E.shape[1]; k = abs(np.exp(2j*np.pi*b).mean()); print("%-14s R %.2f: misfit by start %s | worst / best %.2f | best starts agree %.2f: %s" % (nm, R*q, " ".join("%.2f" % v for v in m), m.max()/m.min(), k, " ".join("%.2f" % v for v in b[:14])), flush=True)
if __name__ == "__main__":
    n, R, t, k = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); N = int(sys.argv[5]) if len(sys.argv) > 5 else 60; x = read(n, t, k*N/R*1.05+1)*128+128; report("%s %.0f s" % (n, t), x, R, .2, k, N)
