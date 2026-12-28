"""loop_free.py : part B3. The whole loop at once, n values free, places of start and end free, silence outside."""
from loop_tones import *; from lib7 import LAG, PH
G = {(0, "webm"): (.9957, .32), (1, "webm"): (.9954, .34), (0, "rar"): (.9917, .86), (1, "rar"): (.9915, .87)}; ST = 8
def table(n, kind): P = np.load(os.environ["ROUND7_TMP"] + "/p100-%d%s.npz" % (n, kind))["P"]; return np.r_[P[:, :-1].T.reshape(-1), np.zeros(2 * PH)]
def parts(tab, t, a, T, n, s):
    """weights of the values k (whole rate n / T, value 0 at a + s values) in the heights at t"""
    X = (t - a) * n / T - s; k0 = np.floor(X).astype(int); j = np.arange(-LAG + 1, LAG); K = k0[:, None] + j[None]; f = (X[:, None] - K + LAG) * PH; i = np.floor(f).astype(int); q = f - i; return K, tab[i] * (1 - q) + tab[i + 1] * q
def design(KW, N, n):
    K, W = KW; W = np.where((K >= 0) & (K < N), W, 0.); return np.stack([np.where(K % n == m, W, 0).sum(1) for m in range(n)], 1)
def fits(tab, t, z, a, b, T, n, ss):
    """z: bytes counted from 128. All (misfit, s, N, values)"""
    o = []
    for s in ss:
        KW = parts(tab, t, a, T, n, s)
        for N in range(int(np.ceil((b - a) * n / T - s - 1.5)) + 1, int(np.floor((b - a) * n / T - s + 1.5)) + 2): A = design(KW, N, n); v, *_ = np.linalg.lstsq(A, z, rcond=None); o.append((np.sqrt(((A @ v - z)**2).mean()), s, N, v + 128))
    return sorted(o, key=lambda q: q[0])
def search(tab, t, z, a, b, T, n): o = fits(tab, t, z, a, b, T, n, np.arange(-1.5, 1.51, .1)); s = o[0][1]; return o[0] if False else fits(tab, t, z, a, b, T, n, np.arange(s - .1, s + .101, .02))[0]
if __name__ == "__main__":
    for c in ((0, "rar"), (1, "rar"), (0, "webm")):
        y = loop(*c); a, b = .2795, (np.flatnonzero(abs(y) > 3)[-1] + 1) / FS; t0, w0, T, _, r = middle(y, a, b); tab = table(*c); g, h = G[c]; k = np.arange(int(a * FS) + 1, int(b * FS), ST); t = k / FS; z = (y[k] + 128 - h) / g - 128; F = {}; print("CLEAN %d %s" % c)
        for n in (3, 4, 5, 6):
            o = fits(tab, t, z, a, b, T, n, np.arange(-1.5, 1.501, .02)); F[n] = o[0]; near = np.array([np.roll(q[3], 0) for q in o if q[0] <= 1.1 * o[0][0]]); m = len(t) // 2; KW = parts(tab, t, a, T, n, o[0][1]); A = design(KW, o[0][2], n); H = [np.linalg.lstsq(A[p], z[p], rcond=None)[0] + 128 for p in (slice(0, m), slice(m, None))]
            print("  %d values: misfit %.2f, first at %+.2f, %d values; %s; (i) spread over %d starts %s; (ii) halves differ by at most %.2f" % (n, *o[0][:3], " ".join("%.2f" % v for v in o[0][3]), len(near), " ".join("%.2f" % v for v in np.ptp(near, 0)), abs(H[0] - H[1]).max()), flush=True)
        q = sorted(F, key=lambda n: F[n][0]); print("  (iv) best %d, next %d: %.2f times worse" % (q[0], q[1], F[q[1]][0] / F[q[0]][0]), flush=True)
        if c == (0, "rar"):
            rng = np.random.default_rng(12); left_ = r[::ST] / g
            for n in (3, 4):
                d = []; 
                for _ in range(40):
                    s = rng.uniform(-.5, .5); v = rng.integers(48, 123, n) - 128.; N = int(round((b - a) * n / T - s)); e = np.resize(np.roll(left_, rng.integers(len(left_))), len(t)); zz = design(parts(tab, t, a, T, n, s), N, n) @ v + e; o = search(tab, t, zz, a, b, T, n); d.append(min((abs(np.roll(o[3], j) - v - 128) for j in range(n)), key=lambda q: q.max()))
                d = np.array(d); print("  (iii) planted, %d values: %.3f of the values right to 0.35, error %.2f" % (n, (d < .35).mean(), np.sqrt((d**2).mean())), flush=True)
