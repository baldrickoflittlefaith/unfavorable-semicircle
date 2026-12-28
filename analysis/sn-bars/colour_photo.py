"""RATE and BELT in colour.  u3, u8, u19 = red, green, blue.   python3 -I colour_photo.py TEMPFOLDER NAME
Exact: numbers fixed by the bars.  Filled: for each pixel, every value 0..38 the bars still allow, times how common that value is
among neighbours (7 x 7) whose red is alike and among all pixels with that red.  Repeated 8 times.  The filled value is the greyest one (nearest to red) in the middle 80% of what is left possible, so
colour appears only where the data ask for it.  (Taking the average instead tints bright areas peach, only because a bright value can seldom be told from a middling one.)
Check: exact pixels are hidden from their own estimate, and the guess from neighbours is compared with the true value."""
import numpy as np, sys
from PIL import Image
T, n = sys.argv[1:3]; OUT = "analysis/sn-bars/pictures/"; s = {"rate": 128, "belt": 365}[n]; N = s * s
L = np.fromfile(f"{T}/{n}.low", "u1").reshape(-1, 37)[:N].astype(int); X = np.fromfile(f"{T}/{n}.exact", "u1").reshape(-1, 37)[:N] > 0
g = np.fromfile(f"{T}/{n}.fit2", np.dtype([("u", "u1", 37), ("g", "f4", (4, 39))]))["g"][:N] if n == "rate" else None; r = L[:, 1]; K = np.arange(39)
def like(j, f, C):
    """C = 0: the bars only. Every value from the limit up is equally possible (that is exact, because the fillers are independent even draws); the limit itself counts a third.
    C > 0: also trust the box edges by that much.  This pulls bright values down (see results), so the pictures use C = 0."""
    i = {0: 8, 1: 19}[j]; l, x = L[:, i - 2], X[:, i - 2]; a = (K >= l[:, None]).astype(np.float32); a[np.arange(N), l] = 1 / 3; a[x] = 0; a[x, l[x]] = 1
    if C: e = np.exp(-np.minimum((g[:, j] - g[:, j].min(1)[:, None]) / 200, 60)); e /= e.sum(1, keepdims=True); a *= (1 - C) + C * 39 * e
    return a.astype(np.float32)
R = r.reshape(s, s)
off = [(dy, dx) for dy in range(-3, 4) for dx in range(-3, 4) if dy or dx]
def shift(a, dy, dx): return np.roll(a, (dy, dx), (0, 1))
def rim(dy, dx):
    m = np.ones((s, s), bool)
    if dy > 0: m[:dy] = 0
    if dy < 0: m[dy:] = 0
    if dx > 0: m[:, :dx] = 0
    if dx < 0: m[:, dx:] = 0
    return m
W = [np.exp(-(dy * dy + dx * dx) / 5 - (np.sqrt(R) * 6 - np.sqrt(shift(R, dy, dx)) * 6) ** 2 / 18).astype(np.float32) * rim(dy, dx) for dy, dx in off]
def solve(l, rounds=8):
    q = l.copy()
    for _ in range(rounds):
        glob = np.zeros((39, 39), np.float32); np.add.at(glob, r, q); glob += .01; glob = np.stack([sum(glob[max(0, v - 1):v + 2]) for v in range(39)]); glob /= glob.sum(1, keepdims=True)
        Q = q.reshape(s, s, 39); p = np.zeros_like(Q); t = np.zeros((s, s, 1), np.float32)
        for w, (dy, dx) in zip(W, off): p += w[..., None] * shift(Q, dy, dx); t += w[..., None]
        p = (p + 1.5 * glob[r].reshape(s, s, 39)) / (t + 1.5); p = p.reshape(N, 39); q = l * p + 1e-20 * (l > 0); q /= q.sum(1, keepdims=True)
    return q, p
best = {}
for S in ((0, .3, .6) if n == "rate" else (0,)):
    out = []
    for j, f, i in ((0, 2, 8), (1, 3, 19)):
        l = like(j, f, S); q, p = solve(l); x = X[:, i - 2]; v = L[:, i - 2]; big = x & (r > 5); lo = p * (K <= 38)
        out.append(q); print(f"trust in edges {S} u{i}: exact pixels, neighbours' guess against the truth: r {np.corrcoef((p * K).sum(1)[x], v[x])[0, 1]:.3f}; where red > 5 ({big.sum()}): r {np.corrcoef((p * K).sum(1)[big], v[big])[0, 1]:.3f}, log score {np.log(p[x, v[x]] + 1e-9).mean():.3f}", flush=True)
    best[S] = out
S = 0; q8, q19 = best[S]; 
def grey(q): c = q.cumsum(1); lo, hi = (c < .1).sum(1), (c < .9).sum(1); return np.clip(r, lo, hi).astype(float), lo, hi
(G, g1, g2), (B, b1, b2) = grey(q8), grey(q19)
print(f"filled pixels where red lies outside the middle 80%, so that the data ask for colour: green {np.mean((r < g1) | (r > g2)):.3f}, blue {np.mean((r < b1) | (r > b2)):.3f}")
x8, x19 = X[:, 6], X[:, 17]; al = x8 & x19
G[x8] = L[x8, 6]; B[x19] = L[x19, 17]
sd = lambda q: np.sqrt(np.maximum((q * K ** 2).sum(1) - (q * K).sum(1) ** 2, 0))
print(f"exact: red 1.000, green {x8.mean():.3f}, blue {x19.mean():.3f}, all three {al.mean():.3f}; spread left in filled green {np.median(sd(q8)[~x8]):.1f}, blue {np.median(sd(q19)[~x19]):.1f} (of 38)")
rgb = np.stack([r, G, B], 1) * 255 / 38; im = np.clip(rgb + .5, 0, 255).astype(np.uint8).reshape(s, s, 3); Image.fromarray(im).save(OUT + n + "-colour-filled.png")
e = im.reshape(N, 3).copy(); e[~al] = (255, 0, 255); Image.fromarray(e.reshape(s, s, 3)).save(OUT + n + "-colour-exact-only.png")
for lo, hi in ((0, 5), (6, 15), (16, 30), (31, 37), (38, 38)): m = (r >= lo) & (r <= hi); print(f"   red {lo}-{hi}: {m.sum()} pixels, mean red green blue {r[m].mean():.1f} {G[m].mean():.1f} {B[m].mean():.1f}")
