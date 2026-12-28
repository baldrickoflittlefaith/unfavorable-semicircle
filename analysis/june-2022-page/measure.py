"""The pictures posted on 2 June 2022: tests B, C and D of CHECKS.txt.   nice python3 -I measure.py PROJECT GOLDEN.npy DUAL.npy LOCK.npy
The .npy files hold the stored Y, U, V of every frame (analysis/forgery-test/yuv.py and dual_yuv.py)."""
import sys, io, numpy as np
from PIL import Image
R, fg, fd, fl = sys.argv[1:5]; D = R + "/sources/community-wiki/docs/"; C = R + "/viewer/composites/"; N = 769
im = lambda f: np.asarray(Image.open(D + f).convert("RGB"))
P, L, B = im("june_22_GOLDEN_version.png"), im("june_22_LOCK_version.png"), im("june_22_brill_composite.jpg")
for f in ("june_22_GOLDEN_version.png", "june_22_LOCK_version.png"): a = np.asarray(Image.open(D + f)); print(f, a.shape, "alpha values", np.unique(a[..., 3]))
rgb = lambda p: np.fromfile(C + p, np.uint8).reshape(-1, 3)
cor = lambda a, b: np.corrcoef(a.ravel().astype(float), b.ravel().astype(float))[0, 1]

print("\nB. ORDER AND SCALE")
def orders(name, X, V, idx):
    r = []
    for t in (0, 1):
        for fy in (0, 1):
            for fx in (0, 1):
                Y = X.transpose(1, 0, 2) if t else X; Y = Y[::-1] if fy else Y; Y = Y[:, ::-1] if fx else Y
                q = Y.reshape(-1, 3)[idx]; r.append((cor(q.mean(1), V.mean(1)), ("rows", "columns")[t] + (", from the end" if fy else ", from the start") + (", each reversed" if fx else "")))
                if (t, fy, fx) == (0, 0, 0): Q = q
    r.sort(reverse=True); print(name, "| best %.4f %s | next %.4f %s" % (*r[0], *r[1]))
    import itertools
    c = sorted(((np.mean([cor(Q[:, p[k]], V[:, k]) for k in range(3)]), "".join("RGB"[j] for j in p)) for p in itertools.permutations(range(3))), reverse=True); print("    colour order best %.4f %s | next %.4f %s" % (*c[0], *c[1]))
g = rgb("one-offs/golden.rgb")[:N * N]; orders("GOLDEN 769 x 769, 30 a second", P, g, np.arange(N * N))
l = rgb("one-offs/lock.rgb"); orders("LOCK 250 x 250, 38 a second", L, l, np.floor(np.arange(len(l)) * 19 / 15 + .35).astype(int))
b = rgb("one-offs/brill-49999-long.rgb"); i = np.floor(np.arange(len(b)) * 19 / 15 + 1 / 3 + 1e-6).astype(int); k = i < 50000; orders("BRILL 1000 x 1000, first 50 rows, BRILL 49999 at 38 a second", B, b[k], i[k])

def fwd(x): r, g, b = (x[..., j].astype(float) for j in range(3)); y = .299 * r + .587 * g + .114 * b; return np.stack([16 + y * 219 / 255, 128 + (b - y) / 1.772 * 224 / 255, 128 + (r - y) / 1.402 * 224 / 255], -1)
def inv(y, u, v): y = (y.astype(np.float32) - 16) * (255 / 219); u = (u.astype(np.float32) - 128) * (255 / 224); v = (v.astype(np.float32) - 128) * (255 / 224); r = y + 1.402 * v; b = y + 1.772 * u; return np.clip(np.rint(np.stack([r, (y - .299 * r - .114 * b) / .587, b], -1)), 0, 255).astype(np.uint8)
key = lambda x: (x[..., 0].astype(np.uint32) << 16) | (x[..., 1].astype(np.uint32) << 8) | x[..., 2]
can = np.zeros(1 << 24, bool); vv, uu = np.meshgrid(np.arange(256), np.arange(256))
for y in range(256): can[key(inv(np.full_like(uu, y), uu, vv))] = 1

print("\nC. GOLDEN AGAINST DUAL (stored numbers Y, U, V; mean difference)")
V = np.load(fg).reshape(N, N, 3).astype(float); d = np.load(fd).astype(float); W = d[np.minimum(np.arange(N * N) * 2 + 1, len(d) - 1)].reshape(N, N, 3); W0 = d[np.minimum(np.arange(N * N) * 2, len(d) - 1)].reshape(N, N, 3); F = fwd(P)
rr, cc = np.ix_(np.arange(0, 104, 2), np.arange(643, 769, 2)); T = W[rr + 19, cc - 154]; T0 = W0[rr + 19, cc - 154]
rect = np.zeros((N, N), bool); rect[rr, cc] = 1
u, ix = np.unique(V[~rect].astype(np.uint8), axis=0, return_inverse=True); ix = ix.ravel(); n = np.bincount(ix); M = np.stack([np.bincount(ix, F[~rect][:, j]) for j in range(3)], 1)   # colour table: video colour -> posted colour
def clean(q):
    out = np.empty_like(q)
    for a, x in enumerate(q):
        e = np.abs(u - x).sum(1); o = np.argsort(e, kind="stable")[:400]; m = np.searchsorted(np.cumsum(n[o]), 30) + 1; o = o[:m]; out[a] = M[o].sum(0) / n[o].sum()
    return out
def smooth(A, h, w): Q = np.pad(A, ((h // 2, h // 2), (w // 2, w // 2), (0, 0)), "edge"); return np.mean([Q[y:y + A.shape[0], x:x + A.shape[1]] for y in range(h) for x in range(w)], 0)
dif = lambda a, t: np.abs(a - t).mean()
G = V[rr, cc]; A = F[rr, cc]; buf = io.BytesIO(); mine = inv(*[np.load(fg).reshape(N, N, 3)[..., j] for j in range(3)]); Image.fromarray(mine).save(buf, "PNG"); mine = np.asarray(Image.open(buf)); K = fwd(mine)
f = {"1 posted picture": dif(A, T), "2 GOLDEN's video": dif(G, T), "3 video, colour table": dif(clean(G.reshape(-1, 3)).reshape(G.shape), T), **{f"4 video, smoothed {h} x {w}": dif(smooth(G, h, w), T) for h, w in ((1, 3), (1, 5), (1, 9), (3, 3))}}
print("rectangle,", T.shape[0] * T.shape[1], "pixels"); [print("   %-28s %.3f" % q) for q in f.items()]; print("   control, our PNG of the video %.3f" % dif(K[rr, cc], T)); print("   the two frames of each DUAL point, against each other %.3f" % dif(T0, T)); print("   posted / smallest of the others: %.3f" % (f["1 posted picture"] / min(list(f.values())[1:])))
a = np.abs(A - T); a0 = np.abs(A - T0); print("   posted colour gives DUAL's stored number (within 0.51): Y %.3f U %.3f V %.3f, all three %.3f; or in either frame, all three %.3f" % (*(a <= .51).mean((0, 1)), (a <= .51).all(2).mean(), ((a <= .51).all(2) | (a0 <= .51).all(2)).mean()))
q = P[rr, cc]; t = inv(*[T[..., j] for j in range(3)]); print("   posted equals DUAL's decoded colour exactly %.3f | posted colours that a video can store %.3f | different colours %d" % ((q == t).all(2).mean(), can[key(q)].mean(), len(np.unique(q.reshape(-1, 3), axis=0))))
gi = g.reshape(-1, 3).astype(int); dr = np.concatenate([rgb(f"series/dual-{j}.rgb") for j in range(10)]).astype(int); pr = dr[np.minimum(np.arange(N * N) * 2 + 1, len(dr) - 1)]
odd = (np.abs(gi - np.roll(gi, 1, 0)).max(1) > 40) & (np.abs(gi - np.roll(gi, -1, 0)).max(1) > 40) & (np.ptp(gi, 1) > 40); h = np.flatnonzero(odd & (np.abs(gi - pr).max(1) <= 6))
Fh, Vh, Th = F.reshape(-1, 3)[h], V.reshape(-1, 3)[h], W.reshape(-1, 3)[h]; print("scattered pixels", len(h), "rows", len(set(h // N))); print("   posted %.3f | GOLDEN's video %.3f | colour table %.3f | control %.3f" % (dif(Fh, Th), dif(Vh, Th), dif(clean(Vh), Th), dif(K.reshape(-1, 3)[h], Th)))
a = np.abs(Fh - Th); print("   within 0.51, all three %.3f | storable %.3f | equal to DUAL decoded %.3f" % ((a <= .51).all(1).mean(), can[key(P.reshape(-1, 3)[h])].mean(), (P.reshape(-1, 3)[h] == inv(Th[:, 0], Th[:, 1], Th[:, 2])).all(1).mean()))

print("\nD. SHARE OF IN-BETWEEN COLOURS THAT A VIDEO CAN STORE"); rng = np.random.default_rng(0)
mid = lambda x: (x.mean(-1) > 40) & (x.min(-1) >= 6) & (x.max(-1) <= 249)
def share(name, x):
    x = x.reshape(-1, 3); m = mid(x); q = x[m]
    if len(q) < 20: print("  %-34s only %d in-between pixels" % (name, len(q))); return
    s = [can[key(np.clip(q.astype(int) + rng.integers(-3, 4, q.shape), 0, 255).astype(np.uint8))].mean() for _ in range(20)]; un, ct = np.unique(q, axis=0, return_counts=True)
    print("  %-34s pixels %6d  storable %.3f  moved at random %.3f (%.3f to %.3f) | %d colours, of which storable %.3f; commonest %s" % (name, len(q), can[key(q)].mean(), np.mean(s), min(s), max(s), len(un), can[key(un)].mean(), [(tuple(int(z) for z in un[j]), int(ct[j]), bool(can[key(un[j])])) for j in np.argsort(-ct)[:4]]))
text = np.zeros((N, N), bool); text[364:367, 387:] = 1; o = ~rect & ~text
parts = {"top left": (slice(0, 384), slice(0, 384)), "top right": (slice(0, 384), slice(384, 769)), "middle left": (slice(384, 700), slice(0, 384)), "middle right": (slice(384, 700), slice(384, 769)), "rows 700 to 768": (slice(700, 769), slice(0, 769))}
share("GOLDEN posted, whole", P); 
for nme, s in parts.items(): m = np.zeros((N, N), bool); m[s] = 1; share("  " + nme + ", without rectangle and text", P[m & o])
share("  DUAL rectangle", P[rect]); share("  text rows", P[text]); share("control: our PNG of the video", mine); share("LOCK posted", L)
