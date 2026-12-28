"""What BROTHER itself allows: layout, channels, line profile, floor. Run before any texture is looked at.
python -B -I analysis/brother-texture/measure.py OUT.npy > measure.txt      saves the 512 x 512 x 3 picture used by the search"""
import re, sys; from pathlib import Path; import numpy as np
from scipy import ndimage as nd
P = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(P / "analysis/pictures-study"))
from pic import load; from unrate import fit, source_index
F = sorted((f for f in (P / "viewer/composites/series").glob("brother-*.rgb") if f.stem != "brother-2b"), key=lambda f: int(re.search(r"\d+", f.stem)[0]))
V = []
for f in F:
    px = load([f]); w, ph, r = fit(px, 23); s = source_index(len(px), 23, ph); s -= s[0]; m = np.bincount(s)
    V.append(np.stack([np.bincount(s, px[:, c]) for c in range(3)], 1) / m[:, None]); print(f.stem, len(px), "->", len(m), "phase %.2f changes at a repeat %.4f chance %.3f" % (ph, w, r))
x = np.concatenate(V); n = len(x); print("total", n)
g = np.log1p(x.sum(1)); cc = lambda a, b: float(np.corrcoef(a.ravel(), b.ravel())[0, 1])
print("\nLAYOUT: likeness of points 512+s apart, s = -4..4:", [round(cc(g[:n - 512 - s], g[512 + s:]), 3) for s in range(-4, 5)])
E_ = np.cumsum([0] + [len(v) for v in V]); print("the same, only across a join between two videos (32 points each side of every join)")
print([(s, round(np.mean([cc(g[max(0, e - 512):e], g[max(0, e - 512) + 512 + s:e + 512 + s]) for e in E_[1:-1]]), 3)) for s in range(-6, 7)])
if n < 262144: x = np.concatenate([x, np.zeros((262144 - n, 3))])
I = x[:262144].reshape(512, 512, 3); np.save(sys.argv[1], I.astype(np.float32))
print("\nCHANNELS: percentiles 0 1 5 25 50 75 95 99 100"); q = [0, 1, 5, 25, 50, 75, 95, 99, 100]
for c in range(3): print("RGB"[c], np.percentile(I[..., c], q).round(1), "mean %.1f" % I[..., c].mean(), "share of commonest value %.3f at %d" % ((lambda b: (b.max() / b.sum(), b.argmax()))(np.bincount(I[..., c].round().astype(int).ravel()))))
print("R-G %.3f R-B %.3f G-B %.3f, high-passed (minus blur 2):" % (cc(I[..., 0], I[..., 1]), cc(I[..., 0], I[..., 2]), cc(I[..., 1], I[..., 2])), [round(cc(*[I[..., k] - nd.gaussian_filter(I[..., k], 2, mode="wrap") for k in p]), 3) for p in ((0, 1), (0, 2), (1, 2))])
sv = np.linalg.svd((I.reshape(-1, 3) - I.reshape(-1, 3).mean(0)), compute_uv=False); print("share of colour variation on one axis %.3f, second %.3f, third %.3f" % tuple(sv ** 2 / (sv ** 2).sum()))
G = I.mean(2)
print("skew %.2f  kurtosis %.2f of brightness; of brightness minus blur 4: %.2f" % ((lambda z: ((z ** 3).mean(), (z ** 4).mean() - 3))((G - G.mean()) / G.std()) + ((lambda z: (z ** 3).mean())((lambda h: (h - h.mean()) / h.std())(G - nd.gaussian_filter(G, 4, mode="wrap"))),)))
print("\nGRAIN: autocorrelation of brightness, lags 0-16"); f = np.fft.fft2(G - G.mean()); a = np.fft.ifft2(abs(f) ** 2).real; a /= a[0, 0]
print("across", a[0, :17].round(3)); print("down  ", a[:17, 0].round(3))
sp = abs(f) ** 2; r = np.hypot(*np.meshgrid(np.fft.fftfreq(512) * 512, np.fft.fftfreq(512) * 512)); print("power by waves per picture:", [(lo, hi, float("%.3g" % (sp[(r >= lo) & (r < hi)].mean() / sp[r < 257].mean()))) for lo, hi in ((1, 4), (4, 8), (8, 16), (16, 32), (32, 64), (64, 128), (128, 192), (192, 257))])
# line profile: at each ridge point (brightest 5% after a light blur, strongest across its direction) read brightness across the line
s = nd.gaussian_filter(G, 1.2, mode="wrap"); hy = nd.gaussian_filter(G, 1.5, (2, 0), mode="wrap"); hx = nd.gaussian_filter(G, 1.5, (0, 2), mode="wrap"); hxy = nd.gaussian_filter(G, 1.5, (1, 1), mode="wrap")
th = .5 * np.arctan2(2 * hxy, hx - hy); l1 = (hx + hy) / 2 - np.hypot((hx - hy) / 2, hxy); th = th + np.pi / 2  # direction of strongest negative bend
for name, S in (("bright lines", l1), ("dark lines", -((hx + hy) / 2 + np.hypot((hx - hy) / 2, hxy)))):
    T = th if name[0] == "b" else th - np.pi / 2; k = S < np.quantile(S, .03); y, X = np.nonzero(k); t = np.arange(-12, 13); u = T[k]
    A = nd.map_coordinates(G, [y[:, None] + t * np.sin(u)[:, None], X[:, None] + t * np.cos(u)[:, None]], order=1, mode="grid-wrap"); m = A.mean(0); print(name, "mean brightness -12..12 px across the line (picture mean %.1f):" % G.mean(), m.round(1))
    # double lines: second ridge at a preferred distance?
    d = A - A.mean(1, keepdims=True); d /= d.std(1, keepdims=True); print("   likeness of brightness at distance d with the line's own, d=0..12:", [(round(float((d[:, 12] * d[:, 12 + j]).mean()), 2)) for j in range(13)])
Q = [G[:256, :256], G[:256, 256:], G[256:, :256], G[256:, 256:]]; print("\nquarters: mean, std", [(round(float(q.mean()), 1), round(float(q.std()), 1)) for q in Q])
