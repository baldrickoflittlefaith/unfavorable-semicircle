"""Part 5 and the pictures.  python3 -B analysis/brill-small/finish.py WORKFOLDER"""
import sys; sys.path.insert(0, "analysis/brill-small")
from model import *; from lib import posted, luma, public
W = sys.argv[1]; P = posted(); Y = luma(P); (B, kB), (L, kL), (N, kN) = public(); X = N.copy(); k = kN.copy(); X[:50][kL] = L[kL]; k[:50] |= kL; X[:30][kB] = B[kB]; k[:30] |= kB; V = X.max(2)
rng = np.random.default_rng(2); fs = {}
def fit(S, q, b, lo, hi, n=40):   # S steps, q = usable; size with blocks of b
    g = np.arange(lo, hi, .02); E = np.exp(-2j * np.pi * np.outer(g / 1000 / b, np.arange(S.shape[1])))
    A = np.array([(s & u).sum(0) for s, u in zip(np.array_split(S, n), np.array_split(q, n))], float); C = np.array([u.sum(0) for u in np.array_split(q, n)], float)
    f = lambda i: g[np.abs(E @ clean(A[i].sum(0) / np.maximum(C[i].sum(0), 1))[0]).argmax()]; r = np.array([f(rng.integers(0, n, n)) for _ in range(100)]); return f(np.arange(n)), r.std()
st = lambda A: np.abs(np.diff(A, axis=1)) > 12
tr = np.r_[0:160, 160:300, 440:580, 720:860]; te = np.r_[300:440, 580:720, 860:1000]
print("5a WHOLE NUMBERS")
for n, A, u in (("columns, training", Y[tr], None), ("columns, test", Y[te], None), ("columns, whole", Y, None), ("columns, videos", V, k), ("rows, training", Y.T[tr], None), ("rows, test", Y.T[te], None), ("rows, whole", Y.T, None)):
    S = st(A); q = np.ones(S.shape, bool) if u is None else u[:, 1:] & u[:, :-1]; print("  BRILL %-18s %.2f +- %.2f" % ((n,) + fit(S, q, 4, 880, 935)))
hit = tot = 0; dev = []
for l in open("analysis/brill-small/controls-key.tsv").read().splitlines()[1:]:
    c = l.split("\t")
    if c[1] not in ("jpeg", "h264"): continue
    A = np.asarray(Image.open(f"{W}/{c[0]}.jpg").convert("L")).astype(float)
    for a, w in ((A, int(c[3])), (A.T, int(c[4]))): S = st(a); v, e = fit(S, np.ones(S.shape, bool), int(c[5]), w - 27 + rng.uniform(-5, 5), w + 27); tot += 1; hit += round(v) == w; dev.append((v - w, e))
d = np.array(dev); print("  controls: true size named in %d of %d; middle distance %.3f, largest %.2f px; stated errors %.3f in the middle; distance over 4 errors and 0.3 px: %d" % (hit, tot, np.median(abs(d[:, 0])), abs(d[:, 0]).max(), np.median(d[:, 1]), ((abs(d[:, 0]) > 4 * d[:, 1]) & (abs(d[:, 0]) > .3)).sum()))
print("5b REPEATED COLUMNS: steps there over steps elsewhere, best shift")
def rep(p, w): u = lambda s: np.floor((np.arange(1000) + .5 + s) * w / 1000); return min((lambda z: p[z].mean() / p[~z].mean())(np.diff(u(s)) == 0) for s in np.arange(0, 1000 / (1000 - w) + 1, .25))
for c, w in (("c07", 914), ("c19", 411), ("c20", 895), ("c22", 781), ("c03", 551), ("c04", 453)): print("  %s %.2f" % (c, rep(profile(np.asarray(Image.open(f"{W}/{c}.jpg").convert("L")).astype(float)), w)), end="")
print("\n  BRILL copy columns %.2f, rows %.2f; videos columns %.2f" % (rep(profile(Y), 907), rep(profile(Y.T), 905), rep(profile(V, 12, k), 907)))
print("5c CELLS IN THE VIDEOS"); ps = np.arange(4.2, 4.6201, .005); cell = lambda p, o: np.floor((np.arange(1000) + .5 - o) / p).astype(int) + 1
def err(A, q, i): n = i.max() + 1; H = np.zeros((1000, n)); H[np.arange(1000), i] = 1; c = (q * 1.) @ H; m = np.where(q, A, 0) @ H / np.maximum(c, 1); g = q & (c[:, i] > 1); return ((A - m[:, i]) ** 2)[g].mean()
v = []; one = np.ones(Y[tr].shape, bool)
for p in ps: o = min(np.arange(0, p, .5), key=lambda o: err(Y[tr], one, cell(p, o))); v.append(err(V, k, cell(p, o)))
v = np.array(v); d = (np.polyval(np.polyfit(ps, v, 1), ps) - v) / v; i = int(d.argmax()); print("  deepest dip %.3f, %.2f%%; elsewhere %.2f%%" % (ps[i], 100 * d[i], 100 * np.delete(d, range(max(0, i - 4), i + 5)).max()))
# pictures
w = lambda n: np.asarray(Image.fromarray(np.eye(n, dtype=np.float32)).resize((1000, n), Image.BILINEAR)).T.astype(float)
sol = lambda A, n: np.linalg.solve(w(n).T @ w(n) + 1e-2 * np.eye(n), w(n).T @ A)
S = np.stack([sol(sol(P[..., c].T, 907).T, 905) for c in range(3)], 2); cx, cy = cell(907 / 907 * 4000 / 907, 3.5), cell(4000 / 905, .5); cx -= cx.min(); cy -= cy.min()
from scipy.ndimage import median as med
lab = cy[:, None] * (cx.max() + 1) + cx[None]; C = np.stack([med(P[..., c], lab, np.arange(lab.max() + 1)).reshape(cy.max() + 1, cx.max() + 1) for c in range(3)], 2)
for n, a in (("cells", C), ("view-907x905", S)):
    a = np.clip(a, 0, 255); D = "analysis/brill-small/"; Image.fromarray(np.rint(a).astype(np.uint8)).save(D + n + ".png"); g = luma(a); Image.fromarray(np.rint(g).astype(np.uint8)).save(D + n + "-grey.png"); lo, hi = np.percentile(g, (2, 98)); Image.fromarray(np.rint(np.clip((g - lo) / (hi - lo), 0, 1) * 255).astype(np.uint8)).save(D + n + "-grey-contrast.png"); print("saved", n, a.shape)
back = C[cy][:, cx]; print("  cells repeated: error against the copy %.3f of the variance, against the videos %.3f" % (((luma(back) - Y) ** 2).mean() / Y.var(), ((luma(back)[:160] - luma(X))[k] ** 2).mean() / luma(X)[k].var()))
print("5d ONCE MORE, on the view of 907 x 905"); g = luma(S)
for n, A in (("columns", g), ("rows", g.T)):
    p = profile(A); t = np.arange(len(p)) + 1; fr = np.arange(1 / 40, 1 / 2.1, .0002); u = lambda v: clean(v)[0]; q = u(p); E = np.exp(-2j * np.pi * np.outer(fr, t)); s = abs(E @ q); free = np.all([abs(fr - j / 16) > .003 for j in range(1, 9)], 0)
    top = max(abs(E[free] @ rng.permutation(q)).max() for _ in range(200)); h = [abs(E @ u(profile(A[a:b]))) for a, b in ((0, len(A) // 2), (len(A) // 2, len(A)))]; i = np.where(free)[0][s[free].argmax()]; print("  %-8s highest %.1f at %.3f px (shuffled: %.1f), halves there %.1f %.1f" % (n, s[i], 1 / fr[i], top, h[0][i], h[1][i]))
