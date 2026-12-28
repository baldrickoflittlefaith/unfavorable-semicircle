"change 3: the shift of every row from its content.   PY -B analysis/jalvinsach-whole/put_back.py > .../put_back.txt  (writes put_back.npy)"
import sys; sys.path.insert(0, "analysis/jalvinsach-whole")
from common import *
from scipy.ndimage import gaussian_filter1d as gf
g = np.random.default_rng(4); sk = np.flatnonzero(GRID).tolist() + LINES; s0 = shifts(skip=sk)[0][:43]; S = np.arange(-25, 26)
use = np.ones((249, 1000)); use[:, sk] = 0
for k in range(43): use[k] *= 1 - np.roll(np.tile(H, 4), s0[k])[700:1700]
rows = np.arange(1, 250); use[rows % 12 == 6] = 0
B = HIGH[1:].any(2); D = MID[1:].any(2) & ~B; X = np.stack([D, B, ~(D | B)]).astype(float) * use            # 3 x rows x 1000
def work(X, use, rounds=40, starts=6, fixed=None, sd=6, along=4, seed=0):
    R = X.shape[1]; g = np.random.default_rng(seed); W = np.exp(-(np.arange(R)[:, None] - np.arange(R)[None]) ** 2 / 2 / sd ** 2); np.fill_diagonal(W, 0); W[W < .01] = 0
    FX = np.fft.rfft(np.roll(X, 0, 2), axis=2); best = None; a = X.sum((1, 2)) / X.sum(); f = np.arange(501)
    for st in range(starts):
        d = g.integers(-25, 26, R); Y = np.stack([[np.roll(X[c, r], -d[r]) for r in range(R)] for c in range(3)]); Z = gf(Y, along, axis=2, mode="wrap"); T = 2.5 * (1 - np.arange(rounds) / rounds * 1.3).clip(0)
        for k in range(rounds):
            tot = 0
            for r in g.permutation(R):
                p = (W[r] @ Z) + 1.5 * a[:, None]; p = np.log(p / p.sum(0)); q = np.fft.irfft((np.conj(np.fft.rfft(p, axis=1)) * FX[:, r]).sum(0), 1000); l = q[S % 1000]      # l[s] = sum x(i) p(i - s)
                m = int((l + T[k] * g.gumbel(size=51)).argmax()) if T[k] > 0 else int(l.argmax()); tot += l[m]
                if S[m] != d[r]: d[r] = S[m]; Y = np.roll(X[:, r], -d[r], 1); Z[:, r] = gf(Y, along, axis=1, mode="wrap")
        if best is None or tot > best[0]: best = (tot, d.copy())
        print(f"      beginning {st + 1}: likelihood {tot:.0f}", flush=True)
    return best
def judge(d, t):
    c = min(range(-25, 26), key=lambda c: np.minimum(abs(d - t - c), 12).sum()); e = abs(d - t - c); return c, np.mean(e <= 4), np.median(e)
if __name__ == "__main__":
    print("without grid rows, grid columns and grey lines; the mask of rows 2 to 44 taken out"); L, d = work(X, use); k = use[:43].sum(1) > 0; c, a, m = judge(d[:43][k], s0[k])
    print(f"rows 2 to 44: {a:.2f} within 4 pixels of the mask's shift, middle error {m:.0f}, common shift {c}"); ch = [judge(d[:43][k], g.permutation(s0[k]))[1] for _ in range(1000)]; print("   1,000 orders of the shifts: middle %.2f, most %.2f" % (np.median(ch), max(ch)))
    q = d[43:]; print("rows 45 to 250: likeness to the row before %.2f; spread %.1f (even over -25 to 25: 14.7)" % (np.corrcoef(q[1:], q[:-1])[0, 1], q.std())); z = d; np.save("analysis/jalvinsach-whole/put_back.npy", z); print("shifts of rows 2 to 250:", z.tolist())
    Y = np.stack([[np.roll(X[c, r], -d[r]) for r in range(249)] for c in range(3)]); U = Y.sum(0); from scipy.ndimage import gaussian_filter as G
    P = G(Y, (0, 6, 4), mode=("nearest", "nearest", "wrap")); P /= P.sum(0); t = g.integers(-25, 26, 249); P = np.stack([[np.roll(P[c, r], t[r]) for r in range(249)] for c in range(3)]); u = g.random((249, 1000)); N = np.stack([u < P[0], (u >= P[0]) & (u < P[0] + P[1]), u >= P[0] + P[1]]) * use
    print("planted picture with new shifts"); L, e = work(N, use, starts=3, seed=5); print("   within 4 pixels %.2f, middle error %.0f (common shift %d)" % (judge(e, t)[1:] + judge(e, t)[:1])); 
    for a in range(0, 249, 50): print("   rows", a + 2, "to", min(250, a + 51), ": %.2f" % (abs(e - t - judge(e, t)[0])[a:a + 50] <= 4).mean())
