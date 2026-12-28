"""texts.py : which texts of 1 to 6 characters can the loop at the end of CLEAN's right channel be? CHECKS.txt, step 2.
Usage as grid.py; first argument: model | control | loop"""
from grid2 import *
from scipy.interpolate import interp1d
W0 = .012; K_ = 126
class Copy:
    """one file: heights of the loop, the known text's wave taken off, and the matrix from the 126 values at 300 a second to the heights"""
    def __init__(s, c):
        s.c = c; s.tab = table(*c); t, z, b, te, (s.g, s.h, _) = sound(c, s.tab); A = weights(s.tab, t, te - (M - 1) / R, M + K_); x0 = te + 1 / R; k = (t >= x0) & (t < b); s.t = t[k] - x0; s.z = (z - A[:, :M] @ TXT)[k]; s.B = A[k][:, M:]; s.b = b - x0
        s.turn = np.floor(s.t / W0).astype(int); s.sets = [s.turn % 2 == 0, s.turn % 2 == 1, np.ones(len(s.t), bool)]; s.GB = [s.B[q].T @ s.B[q] for q in s.sets]; s.n = [q.sum() for q in s.sets]; u = np.arange(len(s.tab)) / PH - LAG; s.p = interp1d(u, s.tab, bounds_error=False, fill_value=0.); s.te = te
    def stats(s, z): return [(s.B[q].T @ z[q], z[q] @ z[q]) for q in s.sets]
    def loopmat(s, n, t0, N):
        """126 x n: values at 300 a second of a loop of n characters whose first stands t0 seconds after the first value"""
        r = n / W0; f = min(r, R); k = np.arange(K_)[:, None] / R; j = np.arange(N)[None]; W = f / r * s.p((k - t0 - j / r) * f); return np.stack([W[:, i::n].sum(1) for i in range(n)], 1)
    def grids(s, n, step=.05):
        """all (t0, N): t0 within 1.5 characters of the join, the last character within 2 of the end"""
        r = n / W0; o = []
        for x in np.arange(-1.5, 1.5, step):
            t0 = x / r
            for N in range(int(np.floor((K_ / R - t0) * r)) - 1, int(np.floor((K_ / R - t0) * r)) + 3): o.append((t0, N))
        return o
    def prepare(s, n, step=.05): s.D = getattr(s, "D", {}); s.D[n] = [(t0, N, W, [W.T @ G @ W for G in s.GB]) for t0, N in s.grids(n, step) for W in (s.loopmat(n, t0, N),)]
    def fit(s, n, st, which=2, ridge=1e-3):
        """best (misfit, t0, N, characters, index) with free characters on the turns `which`"""
        Bz, zz = st[which]; best = None
        for i, (t0, N, W, H) in enumerate(s.D[n]):
            h = H[which]; r = W.T @ Bz; v = np.linalg.solve(h + ridge * np.eye(n), r + ridge * -56.); m = zz - 2 * v @ r + v @ h @ v
            if best is None or m < best[0]: best = (m, t0, N, v, i)
        return (np.sqrt(max(best[0], 0) / s.n[which]), *best[1:])
def leftovers(cp, m, rng):
    """what the model of the known text leaves over on stretches of the main text without a break, laid on the loop's places"""
    f = left(video(*cp.c), 20., 990., 1); L = 21 * 26; long = np.array([ord(ch) for ch in ("...stabilitory...hold" * 26)], float) - 128; out = []; per = 21 / 300.; tk = cp.t + .85; A = weights(cp.tab, tk, 0., L); model = A @ long; X = np.c_[model, np.ones(len(tk))]
    while len(out) < m:
        a = rng.uniform(0, 965); seg = f[int(a * FS):int((a + 2.2) * FS)]; best = None
        for sh in np.arange(0, per, .0004): y = seg[((tk + sh) * FS).round().astype(int)]; e = ((cp.g * model + cp.h - y) ** 2).mean(); best = min(best, (e, sh)) if best else (e, sh)
        q = minimize_scalar(lambda sh: ((cp.g * model + cp.h - np.interp((tk + sh) * FS, np.arange(len(seg)), seg)) ** 2).mean(), bounds=(best[1] - .0004, best[1] + .0004), method="bounded", options=dict(xatol=1e-7)); y = np.interp((tk + q.x) * FS, np.arange(len(seg)), seg); d = (y - cp.h) / cp.g - model
        if d.std() < 1.0: out.append(d)
    return np.array(out)
if __name__ == "__main__" and sys.argv[1] == "model":
    for c in ((0, "rar"), (1, "rar"), (0, "webm"), (1, "webm")):
        cp = Copy(c); st = cp.stats(cp.z); k = np.arange(K_); v = np.linalg.solve(cp.GB[2] + 1e-4 * np.eye(K_), st[2][0] + 1e-4 * -56); fr = np.sqrt(((cp.B @ v - cp.z) ** 2).mean()); print("CLEAN %d %s: 126 free values %.3f" % (*c, fr)); F = {}
        for n in range(1, 7):
            cp.prepare(n, .02); m, t0, N, w, i = cp.fit(n, st); F[n] = m; h = cp.D[n][i][3][2]; sd = np.sqrt(np.diag(np.linalg.inv(h + 1e-9 * np.eye(n)))) * m * np.sqrt(len(cp.t) / 120.)
            print("   %d characters: misfit %.3f (%.2f of the free values'), first at %+.2f characters, %d characters; %s; error if t0 were known %s" % (n, m, m / fr, t0 * n / W0, N, " ".join("%.1f" % (x + 128) for x in w), " ".join("%.2g" % x for x in sd)), flush=True)
        o = sorted(F, key=F.get); print("   best %d, next %d: %.2f times worse; MARK 2a %s" % (o[0], o[1], F[o[1]] / F[o[0]], "PASSED" if F[o[0]] <= 1.2 * fr and F[o[1]] >= 1.5 * F[o[0]] else "MISSED"), flush=True)
    rng = np.random.default_rng(1); d = leftovers(Copy((0, "rar")), 8, rng); print("leftover of known text, CLEAN 0 rar, 8 stretches of 0.42 s: %s" % " ".join("%.2f" % x for x in d.std(1)))
