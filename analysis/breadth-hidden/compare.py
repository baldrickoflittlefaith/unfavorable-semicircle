"""C1': the maps against the project's other pictures and colour lists.   nice PYTHON -B analysis/breadth-hidden/compare.py WORK > analysis/breadth-hidden/compare.txt   (after nature.py)"""
import sys, warnings, numpy as np; sys.path.insert(0, "analysis/colour-text"); warnings.simplefilter("ignore"); from units import units; from scipy.ndimage import zoom, gaussian_filter as gf
W = sys.argv[1]; M = np.load(W + "/maps.npz")["M"]; TH, TW = 16, 128; T = np.stack([gf(m, (2, 2))[4::8, 4::8] for m in M]); FL = {"as it is": (1, 1), "mirrored": (1, -1), "upside down": (-1, 1), "turned": (-1, -1)}
def ncc(I, t):
    """normalised correlation of t (h x w) at every place of I"""
    h, w = t.shape
    if I.shape[0] < h or I.shape[1] < w: return None
    t = t - t.mean(); sh = (I.shape[0] + h, I.shape[1] + w); f = np.fft.irfft2(np.fft.rfft2(I, sh) * np.fft.rfft2(t, sh).conj(), sh)[:I.shape[0] - h + 1, :I.shape[1] - w + 1]; c = lambda v: np.pad(v.cumsum(0).cumsum(1), ((1, 0), (1, 0))); a = lambda C: C[h:, w:] - C[:-h, w:] - C[h:, :-w] + C[:-h, :-w]; n = h * w; v = a(c(I * I)) - a(c(I)) ** 2 / n; return f / np.sqrt(np.maximum(v, 1e-9 * n) * (t ** 2).sum())
def chan(a): r, g, b = np.moveaxis(a.astype(float), -1, 0); return {"red": r, "green": g, "blue": b, "brightness": .3 * r + .59 * g + .11 * b, "red less mean": r - (r + g + b) / 3, "green less mean": g - (r + g + b) / 3, "blue less mean": b - (r + g + b) / 3}
best = {k: [] for k in FL}; n = 0; lists = []
for v, u, a, miss, wd in units():
    lists.append((v + ", " + u, a))
    if not wd or len(a) // wd < 24: continue
    n += 1; I0 = a[:len(a) // wd * wd].reshape(-1, wd, 3)
    for cn, c in chan(I0).items():
        for sx in (1, .75, .5):                                    # part of the other picture's width that the hidden one takes
            for sy in (1, .75, .5, .25, 128 / 1024 * wd / len(I0) * sx):
                sh = (max(TH, round(TH / min(sy, 1))), round(TW / sx)); f = (sh[0] / c.shape[0], sh[1] / c.shape[1]); q = zoom(gf(c, (.4 / f[0], .4 / f[1])), f, order=1)
                q = (q - q.mean()) / (q.std() + 1e-9)
                for nm, (fy, fx) in FL.items():
                    for i, t in enumerate(T):
                        r = ncc(q[::fy, ::fx], t[:, :64])          # searched with the left half
                        if r is None or q.shape[1] < TW: continue
                        r = np.abs(r[:, :q.shape[1] - TW + 1]); j = np.unravel_index(r.argmax(), r.shape); g = q[::fy, ::fx][j[0]:j[0] + TH, j[1] + 64:j[1] + TW]; best[nm].append((float(r[j]), round(float(np.corrcoef(g.ravel(), t[:, 64:].ravel())[0, 1]), 2), v, cn, ("red", "green", "blue", "unchanged")[i], sx, round(sy, 3), j[0].item(), j[1].item()))
print(f"PICTURES: {n} units with a width, {len(best['as it is'])} comparisons each way round. Columns: score on the left half, correlation of the right half at that place, picture, its channel, hidden map, share of width, of height, place")
for nm in FL: print(nm); [print("   ", round(x[0], 3), *x[1:]) for x in sorted(best[nm], reverse=True)[:4]]
z = np.load(W + "/hues.npz"); k = (z["en"] >= 0) & (z["en"] < 293088) & (z["p"] > .9) & (z["h"] < 6); L1 = np.zeros(293088, complex); L1[z["en"][k]] = np.exp(1j * np.pi / 3 * z["h"][k]); H = np.load(W + "/source.npz")["H"].ravel(); L2 = np.where((H >= 0) & (H < 6), np.exp(1j * np.pi / 3 * H), 0); L1[L1 != 0] -= L1[L1 != 0].mean(); L2[L2 != 0] -= L2[L2 != 0].mean()
def hue(a): r, g, b = a.astype(float).T; c = r + g * np.exp(2j * np.pi / 3) + b * np.exp(4j * np.pi / 3); u = np.where(np.abs(c) > 3, c / np.maximum(np.abs(c), 1e-9), 0); v = u != 0; u[v] -= u[v].mean() if v.any() else 0; return u
res = []
for nm, a in lists:
    u = hue(a)
    for wn, L in (("the list", L1), ("the source row by row", L2)):
        for d, q in (("forwards", u), ("backwards", u[::-1])):
            m = 1 << int(np.ceil(np.log2(len(q) + len(L)))); X = lambda A, B: np.fft.ifft(np.fft.fft(A, m) * np.fft.fft(B, m).conj()); on = lambda A: (A != 0).astype(float); c = np.abs(X(q, L)); eq = X(np.abs(q) ** 2, on(L)).real; el = X(on(q), np.abs(L) ** 2).real; ov = X(on(q), on(L)).real; lag = (np.arange(m) + m // 2) % m - m // 2; s = np.sqrt(np.maximum(eq * el, 1e-9)) / np.maximum(ov, 1); t = np.where((ov > 500) & (eq > .05 * ov), c / np.sqrt(np.maximum(ov, 1)) / np.maximum(s, 1e-6), 0); j = t.argmax(); res.append((round(float(t[j]), 2), d, wn, nm, int(lag[j]), int(ov[j]), round(float(c[j] / max(ov[j], 1) / max(s[j], 1e-6)), 3)))
print(f"LISTS: {len(lists)}, every offset with 500 or more places. Columns: score in standard errors, direction, which, list, offset, places, correlation")
for d in ("forwards", "backwards"): print(d); [print("   ", *x) for x in sorted((r for r in res if r[1] == d), reverse=True)[:6]]
