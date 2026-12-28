"""The five drawings of the page 'Did the 2022 account have the originals?'.   Project folder:  PY -B analysis/originals-page/draw.py > analysis/originals-page/draw.txt
turn-explained and rhythm-explained are made-up examples of this project. turn-map, rhythm-bars and brill-parts are measured with the parts of analysis/turned-cause and analysis/brill-genuine."""
import sys; sys.path[:0] = ["analysis/shorter-pages"]
import kit; from kit import *
kit.O = "analysis/originals-page/"
load = lambda d, n: (sys.path.insert(0, d), sys.modules.pop("lib", None), __import__("lib"))[2]

# 1. quarter turn, exaggerated: half of the pixels have the colour of the pixel that lands on them after a quarter turn, none more after a half turn than by chance
rng = np.random.default_rng(11); n = 8; idx = np.arange(n * n).reshape(n, n); q = np.rot90(idx); a = rng.integers(20, 256, (n * n, 3)).astype(float); done = set()
for i in range(n * n):
    o = [i]
    for _ in range(3): o.append(int(q.ravel()[o[-1]]))
    if min(o) not in done: done.add(min(o)); a[o[1]] = a[o[0]]; a[o[3]] = a[o[2]]
a = a.reshape(n, n, 3); t = np.rot90(a); im, d = sheet(1090); S = 56
words(d, 20, 48, "Made-up example by this project, exaggerated", ORANGE, 36)
words(d, 20, 104, "A small picture"); words(d, 530, 104, "The same, turned by 90°")
put(im, a, 20, 125, 448, 448); put(im, t, 530, 125, 448, 448)
same = [(r, c) for r in range(n) for c in range(n) if (a[r, c] == t[r, c]).all()]; print("example: pixels that agree with the turned picture %d of %d; with the half turn %d" % (len(same), n * n, (a == np.rot90(a, 2)).all(2).sum()))
P = [min(same, key=lambda p: (p[0] - u) ** 2 + (p[1] - v) ** 2) for u, v in ((0, 1), (1, 6), (3, 3), (5, 0), (6, 5))]
for k, (r, c) in enumerate(sorted(P)):
    for x0, b in ((20, a), (530, t)):
        d.rectangle([x0 + c * S - 2, 125 + r * S - 2, x0 + c * S + S + 1, 125 + r * S + S + 1], outline="#ffffff", width=5); d.text((x0 + c * S + S // 2, 125 + r * S + S // 2), str(k + 1), font=font(34), fill="#ffffff", anchor="mm", stroke_width=3, stroke_fill="#000000")
words(d, 20, 640, "Places 1 to 5: left pixel, and turned pixel beside it")
for k, (r, c) in enumerate(sorted(P)):
    x = 20 + k * 196; words(d, x, 700, str(k + 1), DIM)
    for m, b in enumerate((a, t)): d.rectangle([x + 34 + m * 64, 664, x + 34 + m * 64 + 62, 726], fill=tuple(int(v) for v in b[r, c]))
words(d, 20, 800, "In a picture without the pattern"); z = rng.integers(20, 256, (5, 2, 3))
for k in range(5):
    x = 20 + k * 196; words(d, x, 860, str(k + 1), DIM)
    for m in range(2): d.rectangle([x + 34 + m * 64, 824, x + 34 + m * 64 + 62, 886], fill=tuple(int(v) for v in z[k, m]))
for y, s in ((960, "Here half of the pixels agree exactly."), (1010, "In LOCK many pixels agree only a little, so that the eye"), (1056, "sees nothing. A sum over thousands of pairs shows it."),): words(d, 20, y, s, DIM, 34)
save(im, "turn-explained.png")

# 2. map of the likeness with the quarter turn for moves of up to 10 pixels
L = load("analysis/turned-cause", "lib"); N = 250; V, C = L.video("lock"), L.copy2022(); gone = ~np.isfinite(V[..., 0])
F = np.asarray(Image.open("analysis/forgery-test/OUR-FAKE-lock-better-not-original.png").convert("RGB")).astype(float)[64:][1::3, 1::3]; print("imitation", F.shape)
def lmap(p, only):
    z = L.less(p[..., 0] - p[..., 1]); q = np.rot90(z); lq = np.rot90(gone); o = np.zeros((21, 21))
    for i in range(-10, 11):
        for j in range(-10, 11): o[i + 10, j + 10] = L.cor(z, np.roll(q, (i, j), (0, 1)), (gone | np.roll(lq, (i, j), (0, 1))) if only else None)
    return o
def paint(m, top=.11): u = np.clip(m / top, -1, 1)[..., None]; bg = np.array([34, 34, 36.]); return bg + np.maximum(u, 0) * (np.array([255, 138, 61]) - bg) + np.maximum(-u, 0) * (np.array([90, 169, 255]) - bg)
im, d = sheet(1160); T = (("The video", None, lmap(V, False)), ("The copy of 2022", "pairs with an unseen pixel", lmap(C, True)), ("This project's imitation", "the same pairs", lmap(F, True)))
for k, (h, s, m) in enumerate(T):
    x, y = (20, 530)[k % 2], (110, 690)[k // 2]; m0 = m[10, 10]; w = m.copy(); w[10, 10] = -9; print(h, "at the exact place %.3f, highest of 440 others %.3f" % (m0, w.max()))
    words(d, x, y - 60, h); words(d, x, y - 18, s or "all pairs of shown pixels", DIM, 34); put(im, paint(m), x, y, 441, 441); d.rectangle([x + 210 - 3, y + 210 - 3, x + 231 + 2, y + 231 + 2], outline="#ffffff", width=3)
    words(d, x + 250, y + 200, ("%.3f" % m0).replace("-", "−"), n=44)
for i, (s, c) in enumerate((("Each square: one move of", INK), ("the turned picture, up to 10", INK), ("pixels each way.", INK), ("White frame: no move.", INK), ("Orange: alike", ORANGE), ("Blue: opposite", BLUE), ("Dark: unrelated", DIM))): words(d, 530, 750 + 56 * i, s, c, 34)
save(im, "turn-map.png")

# 3. rhythm, exaggerated
im, d = sheet(1080); per = 4.411; W = 27; S = 35; X = 25; words(d, 20, 48, "Made-up example by this project, exaggerated", ORANGE, 36)
marks = [round(per * k + 2.2) for k in range(6)]
def patch(shift, h, seed):
    r = np.random.default_rng(seed); g = np.zeros((h, W)); mk = {m + shift for m in marks}
    for y in range(h):
        v = r.integers(40, 230)
        for x in range(W):
            if x and r.random() < (.85 if x in mk else .06): v = (v + r.integers(50, 150)) % 190 + 40
            g[y, x] = v
    return g
for y0, lab, sh, h, sd in ((130, "Known rows", 0, 6, 1), (430, "Unseen rows that belong to them", 0, 6, 2), (730, "Made-up rows with the rhythm out of place", 2, 6, 3)):
    words(d, 20, y0 - 18, lab); g = patch(sh, h, sd); put(im, np.repeat(g[..., None], 3, 2), X, y0, W * S, h * S)
    for m in marks: d.line([X + m * S, y0 - 4, X + m * S, y0 + h * S + 14], fill=ORANGE, width=5)
words(d, 20, 1000, "Orange: every 4.4 columns. Brightness changes there more", DIM, 34); words(d, 20, 1046, "often. In BRILL the excess is at most 40% in the videos.", DIM, 34); save(im, "rhythm-explained.png")

# 4. BRILL's two rhythms as bars
B = load("analysis/brill-genuine", "lib"); (b, kb), (l, kl), (nn, kn) = B.public(); X_ = nn.copy(); k = kn.copy()
for x, m in ((l, kl), (b, kb)): e = len(x); X_[:e][m] = x[m]; k[:e] |= m
mx = X_.max(2); post = B.posted(); K2 = B.jpeg(np.asarray(Image.open("analysis/forgery-test/OUR-RECONSTRUCTION-brill-not-original.png").convert("RGB")).astype(float)[-1000:]); K3 = np.asarray(Image.open("analysis/brill-genuine/OUR-PATCHWORK-not-original.jpg")).astype(float)
def vid(ax):
    p, r = (mx[:, :-1], mx[:, 1:]) if ax else (mx[:-1], mx[1:]); w = (k[:, :-1] & k[:, 1:]) if ax else (k[:-1] & k[1:]); o = 0 if ax else 1; return ((np.abs(p - r) > 6) & w).sum(o) / np.maximum(w.sum(o), 1)
def fold(v, per, first): u = (np.arange(len(v)) + first) / per % 1; e = B.even(v) / v.mean() * 100; return np.array([e[(u * 9).astype(int) == i].mean() for i in range(9)])
im, d = sheet(1100); words(d, 20, 48, "Columns, period 4.411"); words(d, 530, 48, "Rows, period 4.419")
for r, (h, Q, c) in enumerate((("Public videos, rows 0 to 159", None, BLUE), ("Copy of 2022, rows 160 to 999", post, BLUE), ("This project's imitation, rows 160 to 999", K2, ORANGE), ("Patchwork of public pixels, rows 160 to 999", K3, ORANGE))):
    y = 110 + (0, 345, 610, 860)[r]; words(d, 20, y, h, c, 34)
    for j, (ax, per) in enumerate(((1, 1 / .22671), (0, 1 / .22628))):
        v = fold(vid(ax), per, 0) if Q is None else fold(B.steps(B.luma(Q)[160:], ax, 12), per, 0 if ax else 160); print(h, "columns" if ax else "rows", np.round(v, 1)); x0 = 20 + 510 * j; mid = y + (170, 120, 120, 90)[r]; d.line([x0, mid, x0 + 450, mid], fill=DIM, width=2)
        for i, e in enumerate(v): t0, t1 = sorted((mid - e * 2.8, mid)); d.rectangle([x0 + i * 50 + 4, t0, x0 + i * 50 + 45, max(t1, t0 + 1)], fill=c)
        if r == 0: g = int(np.argmax(v)); words(d, x0 + g * 50 + 56, mid - v[g] * 2.8 - 6, "+%.0f%%" % v[g], n=34)
save(im, "rhythm-bars.png")

# 5. which part of BRILL the videos show
im, d = sheet(760); y = 20; img = post[:, :]; put(im, img, 20, y, 720, 720, True); d.rectangle([20, y, 739, y + 115], outline=ORANGE, width=5)
for i, (s, c) in enumerate((("Rows 0 to 159:", ORANGE), ("in part shown", INK), ("by videos", INK))): words(d, 760, 58 + 44 * i, s, c, 34)
for i, (s, c) in enumerate((("Rows 160", BLUE), ("to 999:", BLUE), ("in no known", INK), ("video", INK))): words(d, 760, 380 + 44 * i, s, c, 34)
save(im, "brill-parts.png")
