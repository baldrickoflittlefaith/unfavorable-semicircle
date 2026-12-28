"""Question 2c: can the outlines be filled with two shades? And the level pictures.   ... fill.py PICTURE"""
from common import *
from PIL import Image, ImageDraw
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
f = open(OUT + "fill.txt", "w"); rng = np.random.default_rng(6)
def say(*a): print(*a); print(*a, file=f)
def areas(w):
    h, k = w.shape; o = ~w; n = np.arange(h * k).reshape(h, k); E = [(n[:-1][o[:-1] & o[1:]], n[1:][o[:-1] & o[1:]]), (n[:, :-1][o[:, :-1] & o[:, 1:]], n[:, 1:][o[:, :-1] & o[:, 1:]])]
    st = np.zeros((h, k), bool); st[:-1, 1:] = o[:-1, 1:] & o[1:, :-1] & w[:-1, :-1] & w[1:, 1:]      # step from (r, c) to (r + 1, c - 1) with both sides lit
    a = np.zeros((h + 4, k + 4), bool); a[2:-2, 2:-2] = st; S = lambda i: a[2 + i:h + 2 + i, 2 - i:k + 2 - i]; run = st & ((S(1) & S(2)) | (S(-1) & S(1)) | (S(-1) & S(-2))); r, c = np.nonzero(run); E.append((n[r, c], n[r + 1, c - 1]))
    i, j = np.concatenate([e[0] for e in E]), np.concatenate([e[1] for e in E]); L = connected_components(coo_matrix((np.ones(len(i)), (i, j)), (h * k,) * 2), False)[1].reshape(h, k); L[w] = -1
    s = np.bincount(L[o], minlength=h * k); L[(L >= 0) & (s[L] < 3)] = -1; u, v = np.unique(L[L >= 0], return_inverse=True); M = np.full((h, k), -1); M[L >= 0] = v; return M
def meet(L):
    h, k = L.shape; m = L.max() + 1; W = np.zeros((m, m)); P = np.full((h + 10, k + 10), -2); P[5:-5, 5:-5] = L; at = lambda dr, dc: P[5 + dr:5 + dr + h, 5 + dc:5 + dc + k]
    for d in ((0, 1), (1, 0), (1, 1), (1, -1)):
        go = L >= 0
        for t in range(1, 6):
            q = at(d[0] * t, d[1] * t)
            if t > 1: e = go & (q >= 0); np.add.at(W, (L[e], q[e]), 1)
            go = go & (q == -1)
    return W + W.T
def shade(W, starts=200):
    m = len(W); O = W - np.diag(np.diag(W)); tot = W.sum() / 2; best = (-1, None)
    for _ in range(starts):
        s = rng.choice([-1., 1.], m); 
        for _ in range(4 * m + 20):
            gain = s * (O @ s); i = int(gain.argmax())
            if gain[i] <= 1e-9: break
            s[i] = -s[i]
        v = (O * (np.outer(s, s) < 0)).sum() / 2 / max(tot, 1)
        if v > best[0]: best = (v, s.copy())
    return best
def fill(w, starts=200):
    L = areas(w); W = meet(L); v, s = shade(W, starts); big = int(np.bincount(L[L >= 0]).argmax()); s = s * -s[big]; return L, v, s, big      # the largest area is dark (-1)
def paint(L, s):
    from scipy.ndimage import distance_transform_edt
    i = distance_transform_edt(L < 0, return_distances=False, return_indices=True); return np.where(s[L[tuple(i)]] > 0, 225., 25.)
two = np.minimum(g, 255); mid = np.roll(two, (-0, -0), (0, 1))
def cut(img, r0, c0, h, w): return img[np.ix_(np.arange(r0, r0 + h) % 512, np.arange(c0, c0 + w) % 512)]
H = dict(r0=338, c0=-28, h=128, w=128)                                   # the corner copy; the middle copy lies 256 rows higher and 256 columns further right
Rk, Ck = np.mgrid[H["r0"]:H["r0"] + H["h"], H["c0"]:H["c0"] + H["w"]]; K, V = Rk + Ck, Ck - Rk
corner = cut(two, **H); middle = cut(two, H["r0"] - 256, H["c0"] + 256, H["h"], H["w"]); mean = np.where(V <= -361, (corner + middle) / 2, middle)
box = (K >= 360) & (K <= 496) & (V >= -408) & (V <= -356)
def bars(L, big):
    a = b = 0
    for v in range(-395, -367):
        z = [L[r - H["r0"], c - H["c0"]] for k in range(366, 492) if (k + v) % 2 == 0 for r, c in [((k - v) // 2, (k + v) // 2)]]; i = 0
        while i < len(z):
            j = i
            while j < len(z) and z[j] == z[i]: j += 1
            if z[i] >= 0 and i > 0 and j < len(z): b += 1; a += z[i] == big
            i = j
    return a, b
def judge(n, img, thr):
    w = (img > thr) & box; w |= ~box & (img > thr); L, v, s, big = fill(w); a, b = bars(L, big); LB = np.where(box, L, -2)
    L2 = areas(np.where(box, img > thr, False)); v2 = shade(meet(np.where(box, L2, -1)))[0]
    say(f"{n}: {(w & box).sum()} wall pixels in the box, {L.max() + 1} areas in the cut-out; wall length that parts two shades {v:.3f}, in the box alone {v2:.3f}; stretches between walls on the lines of the bars {b}, of them in the largest area {a} ({a / max(b, 1):.2f})"); return L, s, v2
R = {n: judge(n, i, t) for n, i, t in (("corner copy", corner, 30), ("middle copy", middle, 30), ("average of both", mean, 50))}
nb = ((corner > 30) & box).sum(); z = []
while len(z) < 200:
    r0, c0 = rng.integers(0, 512, 2); w = (cut(two, r0, c0, 128, 128) > 30) & box
    if abs(w.sum() - nb) <= .25 * nb: z.append(shade(meet(np.where(box, areas(w), -1)), 40)[0])
z = np.array(z); say(f"200 other places of the same shape with as many lit pixels: parting two shades {np.median(z):.3f} in the middle, highest {z.max():.3f}; as much as the corner copy {(z >= R['corner copy'][2]).mean():.3f}, the average {(z >= R['average of both'][2]).mean():.3f}")
from scipy.ndimage import minimum_filter, rotate
ok = []
for t in range(20):
    I = np.zeros((190, 190)); k = 30
    while k < 160: q = rng.integers(3, 9); I[76:114, k:min(k + q, 160)] = 1; k += q + rng.integers(3, 9)
    I = (rotate(I, -45, reshape=False, order=1) > .5).astype(float)[31:159, 31:159]; L, v, s, b = fill(I > minimum_filter(I, 3), 40); P = paint(L, s) > 100; ok.append((v, (P & (I > 0)).sum() / (P | (I > 0)).sum(), (P == (I > 0)).mean()))
ok = np.array(ok); say(f"control, 20 sets of bars drawn by this program, turned and outlined: wall length that parts two shades {np.median(ok[:, 0]):.3f}; bars recovered, overlap in the middle {np.median(ok[:, 1]):.3f}, lowest {ok[:, 1].min():.3f}; pixels right {np.median(ok[:, 2]):.3f}")
# pictures: level views at 6 times, each pixel a square on its corner
def level(img, k0, k1, v0, v1, r0, c0, Z=6):
    u = Z / 2 ** .5; X, Y = np.meshgrid(np.arange(int((k1 - k0) * u)), np.arange(int((v1 - v0) * u))); k = k0 + (X + .5) / u; v = v1 - (Y + .5) / u
    r, c = np.round((k - v) / 2).astype(int) - r0, np.round((k + v) / 2).astype(int) - c0; ins = (r >= 0) & (c >= 0) & (r < img.shape[0]) & (c < img.shape[1]); return np.where(ins, img[r.clip(0, img.shape[0] - 1), c.clip(0, img.shape[1] - 1)], 0)
def label(x, t): i = Image.fromarray(x.clip(0, 255).astype(np.uint8)); o = Image.new("L", (i.size[0], i.size[1] + 18), 90); o.paste(i, (0, 18)); ImageDraw.Draw(o).text((4, 3), t, fill=255); return o
def stack(P, col=1, gap=8):
    w = max(p.size[0] for p in P); h = max(p.size[1] for p in P); n = -(-len(P) // col); o = Image.new("L", (col * (w + gap) - gap, n * (h + gap) - gap), 90)
    for i, p in enumerate(P): o.paste(p, (i % col * (w + gap), i // col * (h + gap)))
    return o
b = (360, 496, -408, -300); B4 = (360, 496, -408, -356); lv = lambda im, q=b: level(im, *q, H["r0"], H["c0"])
stack([label(lv(corner), "corner copy, raw pixels, turned by 45 degrees (it ends at the edge of the square)"), label(lv(middle), "middle copy, raw pixels: the bars go on beyond that edge"), label(lv(mean), "average of both copies up to the edge, the middle copy alone above it")]).save(OUT + "band-two-copies.png")
FL = {n: paint(R[n][0], R[n][1]) for n in R}
O = {"as turned": lambda x: x, "turned by 180 degrees": lambda x: x[::-1, ::-1], "mirrored left to right": lambda x: x[:, ::-1], "mirrored top to bottom": lambda x: x[::-1]}
stack([label(h(lv(x)), f"{n}: {t}") for n, h in O.items() for t, x in (("raw pixels, average", mean), ("filled (FAILED: the outlines are not closed)", FL["average of both"]))], 2).save(OUT + "band-four-ways.png")
# rectangles
Q = dict(r0=135, c0=190, h=110, w=110); rm = cut(two, **Q); rc = cut(two, Q["r0"] + 256, Q["c0"] + 256, 110, 110); ra = (rm + rc) / 2
L, v, s, big = fill(ra > 50); a = areas(ra > 50); n = np.bincount(a[a >= 0]); say(f"rectangles, average of both copies: likeness of the copies {np.corrcoef(rm.ravel(), rc.ravel())[0, 1]:.3f}; {a.max() + 1} areas, sizes {sorted(n.tolist(), reverse=True)[:8]}; wall length that parts two shades {v:.3f}")
q = (370, 480, -5, 105); lr = lambda im: level(im, *q, Q["r0"], Q["c0"]); FR = paint(L, s)
stack([label(lr(rm), "rectangles, middle copy, raw pixels"), label(lr(rc), "corner copy, raw pixels"), label(lr(ra), "average"), label(lr(FR), "average, filled (outlines not closed)")], 2).save(OUT + "rectangles-two-copies.png")
stack([label(h(lr(x)), f"{n}: {t}") for n, h in O.items() for t, x in (("raw pixels, average", ra), ("filled (outlines not closed)", FR))], 2).save(OUT + "rectangles-four-ways.png")
