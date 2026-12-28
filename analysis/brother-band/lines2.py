"""Question 1, angles measured again: the angle at which the brightness falls into the fewest parallel strips.   ... lines2.py PICTURE LINES.npz"""
from common import *
from scipy.ndimage import gaussian_filter1d
dev = lambda t, k: (t - k + 90) % 180 - 90; f = open(OUT + "lines2.txt", "w")
def say(*a): print(*a); print(*a, file=f)
def energy(y, x, w, th, bins=.1, s=.7):      # y up; sum of squares of the smoothed projection, one for each angle
    y = y - y.mean(); x = x - x.mean(); R = np.hypot(y, x).max() + 4; n = int(2 * R / bins) + 1; E = []
    for t in np.deg2rad(th): h = np.bincount(((-x * np.sin(t) + y * np.cos(t) + R) / bins).astype(int), w, n); E.append((gaussian_filter1d(h, s / bins) ** 2).sum())
    return np.array(E)
def best(y, x, w, c, half=6, step=.1):
    th = np.arange(c - half, c + half + step / 2, step); E = energy(y, x, w, th); i = int(E.argmax())
    return th[i]
def fit(img, q):
    th, ln, cy, cx = q[0], q[2], q[3], q[4]; t = np.deg2rad(th); r, c = np.nonzero(img); y = -(r - cy); x = c - cx; u = x * np.cos(t) + y * np.sin(t); d = -x * np.sin(t) + y * np.cos(t)
    k = (abs(u) <= ln / 2) & (abs(d) <= 3); y, x, u, w = y[k], x[k], u[k], np.minimum(img[r[k], c[k]], 130); a = best(y, x, w, th); p = np.floor(u / 2).astype(int) % 2 == 0
    h = [best(y[p], x[p], w[p], th), best(y[~p], x[~p], w[~p], th)]; return a % 180, max(abs(h[0] - h[1]) / 2, np.rad2deg(.3 / ln))
import lines as LN
rng = np.random.default_rng(2); G = np.where(lit, g, 0); res = []
for tr in range(8):
    z = np.zeros((512, 512)); T = []
    for i in range(5):
        for j in range(5):
            th = rng.uniform(40, 50) if rng.random() < .5 else rng.uniform(-5, 5); L = rng.uniform(25, 60); s = np.linspace(-L / 2, L / 2, 400); t = np.deg2rad(th); wd = rng.integers(1, 4)
            for b in (0, 5):
                for v in range(wd):
                    sh = (0, v) if abs(th) > 20 else (v, 0); z[np.round(50 + 100 * i - s * np.sin(t) - b * np.cos(t)).astype(int) + sh[0], np.round(50 + 100 * j + s * np.cos(t) - b * np.sin(t)).astype(int) + sh[1]] = 125
            T.append((50 + 100 * i, 50 + 100 * j, th, L))
    o = LN.runs(z > 0)[0]
    for y, x, th, L in T:
        k = [q for q in o if abs(q[3] - y) < 12 and abs(q[4] - x) < 12]
        if k: q = max(k, key=lambda q: q[2]); a, s_ = fit(z, q); res.append((abs(dev(q[0], th)), dev(a, th), s_))
        else: res.append((np.nan,) * 3)
res = np.array(res); ok = np.isfinite(res[:, 0]); say(f"control, wide and double lines: found {ok.sum()} of {len(res)}, within 3 uncertainties {(abs(res[ok, 1]) <= 3 * res[ok, 2]).mean():.3f}, mean error {res[ok, 1].mean():+.2f}, median size {np.median(abs(res[ok, 1])):.2f} (first fit: {np.median(res[ok, 0]):.2f})")
Z = np.load(sys.argv[2]); L, qu = Z["L"], Z["quiet"]; M = np.array([fit(G, q) for q in L]); np.savez(sys.argv[2].replace(".npz", "2.npz"), L=L, quiet=qu, M=M)
fam = np.array([min((0, 45, 90, 135), key=lambda k: abs(dev(t, k))) for t in M[:, 0]]); d = np.array([dev(t, k) for t, k in zip(M[:, 0], fam)])
def mean(k): w = 1 / M[k, 1] ** 2; m = (w * d[k]).sum() / w.sum(); chi = (w * (d[k] - m) ** 2).sum() / max(k.sum() - 1, 1); return m, max(1, chi ** .5) / w.sum() ** .5
def grp(n, k):
    for F in (0, 45, 90, 135):
        j = k & (fam == F) & (abs(d) <= 3)
        if j.sum(): m, s = mean(j); say(f"  {n}, near {F}: {j.sum()} lines, length {L[j, 2].sum():.0f}, mean {F + m:.2f} +- {s:.2f}, within 0.15 of it {(abs(d[j]) < .15).sum()}, median {F + np.median(d[j]):.2f}")
    j = k & (abs(d) > 3); say(f"  {n}, other: {j.sum()} lines, length {L[j, 2].sum():.0f}:", " ".join(f"{M[i, 0]:.1f}+-{M[i, 1]:.1f} at row {L[i, 3]:.0f} column {L[i, 4]:.0f} length {L[i, 2]:.0f};" for i in np.nonzero(j)[0][:14]))
say(f"empty ground: share of length over 3 degrees off the four directions {L[qu & (abs(d) > 3), 2].sum() / L[qu, 2].sum():.3f}"); grp("empty ground", qu)
BOX = {"band": (368, 440, 0, 68), "rectangles, middle": (155, 235, 215, 265), "rectangles, lower left": (425, 477, 0, 16), "rectangles, right": (408, 470, 474, 512), "bars, right": (225, 350, 340, 512), "bars, upper middle": (90, 186, 240, 350), "long lines, lower left": (472, 503, 0, 130), "grid, upper middle": (0, 70, 140, 260)}
for n, (a, b, c, e) in BOX.items(): grp(n + " (all lines in the box)", (L[:, 3] >= a) & (L[:, 3] < b) & (L[:, 4] >= c) & (L[:, 4] < e))
TH = np.arange(0, 180, .5)
def box(a, b, c, e, n=100):
    S = np.minimum(G[a:b, c:e], 130); S = S[:S.shape[0] // 8 * 8, :S.shape[1] // 8 * 8]; r, q = np.nonzero(S)
    if len(r) < 60: return None
    y = -r.astype(float); x = q.astype(float); w = S[r, q]; base = np.zeros((20, len(TH))); T4 = TH
    def blocks(): return np.concatenate([S.reshape(S.shape[0] // 8, 8, -1, 8).transpose(0, 2, 1, 3).reshape(-1, 64)])
    B = blocks()
    for i in range(20): P = rng.permuted(B, axis=1).reshape(S.shape[0] // 8, -1, 8, 8).transpose(0, 2, 1, 3).reshape(S.shape); rr, qq = np.nonzero(P); base[i] = energy(-rr.astype(float), qq.astype(float), P[rr, qq], T4)
    mu, sd = base.mean(0), base.std(0).mean(); E = (energy(y, x, w, T4) - mu) / mu; nul = ((base - mu) / mu).max(); return E, nul, (y, x, w)
say("all pixels of a box together: peaks of the sharpness over the shuffled mean (share), the highest of 20 shuffled copies x 360 angles, and the angle finely, +- by redrawing pieces")
def fine(p, c, n=60):
    y, x, w = p; a = best(y, x, w, c, 4); key = (np.floor(y / 8).astype(int) * 1000 + np.floor(x / 8).astype(int)); u, inv = np.unique(key, return_inverse=True)
    v = [best(y, x, w * rng.multinomial(len(u), np.ones(len(u)) / len(u))[inv], c, 4, .2) for _ in range(n)]; return a % 180, np.std(v)
for n, bx in BOX.items():
    q = box(*bx)
    if q is None: say(f"  {n}: too few lit pixels"); continue
    E, nul, p = q; pk = [i for i in range(360) if E[i] == max(E[np.arange(i - 16, i + 17) % 360]) and E[i] > nul]; pk.sort(key=lambda i: -E[i])
    say(f"  {n}: shuffled at most {nul:.3f} |", "; ".join("%.1f +- %.1f (%.2f)" % (*fine(p, TH[i]), E[i]) for i in pk[:4]) or "none")
say("map: squares of 64, the strongest direction and its height over the highest shuffled copy (- if none)"); mp = np.full((8, 8), np.nan)
for i in range(8):
    row = []
    for j in range(8):
        q = box(i * 64, i * 64 + 64, j * 64, j * 64 + 64)
        if q is None or q[0].max() <= q[1]: row.append("-"); continue
        k = int(q[0].argmax()); mp[i, j] = TH[k]; row.append(f"{TH[k]:.1f}({q[0][k] / q[1]:.1f}x)")
    say("  " + " ".join(f"{x:>12s}" for x in row))
np.save(sys.argv[2].replace(".npz", "-map.npy"), mp)
