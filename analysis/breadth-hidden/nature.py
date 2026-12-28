"""H2, J1', S1', Q1: what kind of picture.   nice PYTHON -B analysis/breadth-hidden/nature.py WORK > analysis/breadth-hidden/nature.txt   (after decode.py)   Leaves WORK/maps.npz"""
import sys, numpy as np; from scipy.ndimage import gaussian_filter as gf
W = sys.argv[1]; z = np.load(W + "/source.npz"); H, ot = z["H"], z["other"]; rng = np.random.default_rng(0); k = H >= 0; c = k & (H < 6)
BIT = np.array([[1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 1, 1], [0, 0, 1], [1, 0, 1], [0, 0, 0]])
def share(v, ok, s): return gf((v & ok).astype(float), s) / np.maximum(gf(ok.astype(float), s), 1e-3)
def cor(a, b): return round(float(np.corrcoef(a.ravel(), b.ravel())[0, 1]), 3)
# H2
h2 = np.load(W + "/hues.npz"); N = 293088; ok = h2["wide"] & (h2["en"] >= 0) & (h2["en"] < N); e = h2["en"][ok]; o = h2["oth"][ok]
def near(o): M = np.zeros((213 + 4, 1376 + 6), int); y, x = e[o] // 1376 + 2, e[o] % 1376 + 3; M[y, x] = 1; t = sum(M[y + a, x + b] for a in range(-2, 3) for b in range(-3, 4)) - 1; return np.mean(t > 0)
r = [near(rng.permutation(o)) for _ in range(20)]; print(f"H2 other hues: {o.sum()} of {ok.sum()} strong corners; with another one near {near(o):.3f}, shuffled {np.mean(r):.3f} (highest {np.max(r):.3f})"); y, x = e[o] // 1376, e[o] % 1376; print("   per tenth of the width:", np.histogram(x, 10, (0, 1376))[0].tolist(), "per tenth of the height:", np.histogram(y, 10, (0, 213))[0].tolist(), "; strong corners per tenth of the width:", np.histogram(e % 1376, 10, (0, 1376))[0].tolist(), "height:", np.histogram(e // 1376, 10, (0, 213))[0].tolist())
# J1
def same(A, ax): a, b = (A[:, :-1], A[:, 1:]) if ax else (A[:-1], A[1:]); q = (a >= 0) & (b >= 0); return (q & (a == b)).sum(1 - ax), q.sum(1 - ax)
for nm, ax in (("right neighbour by column", 1), ("lower neighbour by row", 0)):
    for m in (2, 4, 8, 16):
        out = []
        for hf in (0, 1):
            A = np.array_split(H, 2, axis=1 - ax)[hf]; s, n = same(A, ax); i = np.arange(len(s)) % m; p = np.array([s[i == j].sum() / n[i == j].sum() for j in range(m)]); nn = n.sum() / m; se = np.sqrt(p.mean() * (1 - p.mean()) / nn); out.append(f"{p.min():.3f}-{p.max():.3f} (greatest distance {np.abs(p - p.mean()).max() / se:.1f} errors)")
        print(f"J1 {nm} mod {m}: halves", out)
    s, n = same(H, ax); v = s / np.maximum(n, 1); v = v[2:-2]; F = np.abs(np.fft.rfft((v - gf(v, 8)) * np.hanning(len(v)))); j = F.argmax(); print("   highest peak of the agreement's spectrum over the middle:", round(float(F[j] / np.median(F)), 1), "at period", round(len(v) / max(j, 1), 2))
# S1
red = np.isin(H, (0, 1, 5)); ev = np.arange(1024) % 2 == 0
def halves(H): red = np.isin(H, (0, 1, 5)); c = (H >= 0) & (H < 6); e = (np.arange(H.shape[1]) % 2 == 0)[None]; return share(red, c & e, (1.5, 6)), share(red, c & ~e, (1.5, 6))
print("S1 red share, even against odd columns:", cor(*halves(H)), "; columns shuffled:", cor(*halves(H[:, rng.permutation(1024)])), "; rows shuffled:", cor(*halves(H[rng.permutation(128)])), "; all pixels shuffled:", cor(*halves(rng.permutation(H.ravel()).reshape(H.shape))))
G = np.full(N, -1); q = (h2["en"] >= 0) & (h2["en"] < N) & (h2["p"] > .95); G[h2["en"][q]] = h2["h"][q]
for w in (1376, 1300, 1344, 1408): A = G[:N // w * w].reshape(-1, w); a, b = share(np.isin(A, (0, 1, 5)), (A >= 0) & (A < 6) & (np.arange(len(A)) % 5 < 2)[:, None], (2.5, 8)), share(np.isin(A, (0, 1, 5)), (A >= 0) & (A < 6) & np.isin(np.arange(len(A)) % 5, (3,))[:, None], (2.5, 8)); print(f"   the list {w} wide, rows 0-1 of every 5 against row 3:", cor(a, b))
# Q1
a = share(red, c & ev[None], (1.5, 6))
for lo, hi in ((0, .03), (.03, .2), (.2, .35), (.35, .5), (.5, 1.01)): s = k & ~ev[None] & (a >= lo) & (a < hi); n = np.bincount(H[s], minlength=7); print(f"Q1 red share of the even columns {lo}-{hi}: {s.sum()} odd-column pixels; red yellow green cyan blue magenta unchanged:", (n / n.sum()).round(3).tolist())
b = BIT[np.maximum(H, 0)]; M = np.stack([share(b[..., i] == 1, c, (1.5, 6)) for i in range(3)] + [share(H == 6, k, (1.5, 6))]); np.savez(W + "/maps.npz", M=M)
X = np.where(c, 1., 0)[None] * np.moveaxis(b, -1, 0); X -= (X.sum((1, 2)) / c.sum())[:, None, None] * c; F = np.abs(np.fft.fft2(X)) ** 2; F /= F.mean((1, 2), keepdims=True)
for i, n in enumerate(("red", "green", "blue")): print(f"spectrum {n}: power (1 = white noise) at rows 0-0.05 cycles x columns 0.02-0.1:", round(float(F[i][:7, 20:102].mean()), 2), "; rows 0.45-0.5 x columns 0-0.1:", round(float(F[i][58:71, :102].mean()), 2), "; rows 0.45-0.5 x columns 0.4-0.5:", round(float(F[i][58:71, 410:512].mean()), 2))
