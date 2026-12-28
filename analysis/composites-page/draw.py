"""The drawings of the page Composites. From the project folder:
OMP_NUM_THREADS=1 nice python3 -B analysis/composites-page/draw.py"""
import sys, glob, subprocess; sys.path[:0] = ["analysis/shorter-pages", "analysis/composites-page"]
import kit; from kit import *; from measure import load, once, curve, rng, turned
kit.O = "analysis/composites-page/"; C = "viewer/composites/"
lock = load("one-offs/lock.rgb")[0]; br = lambda a, k=1.5: np.asarray(a, float) * k
def rows(a, w, full=None):                       # w may be a fraction: each row then starts at the nearest whole pixel
    W = int(np.ceil(w)); h = int(np.ceil(len(a) / w)); g = np.zeros((h, W, 3)); k = np.arange(len(a)); r = np.minimum((k / w + 1e-9).astype(int), h - 1); c = np.minimum((k - r * w + 1e-9).astype(int), W - 1); g[r, c] = a; return g
# 1. frames, a row, the picture
ROW = 110; at0 = int(round(ROW * 197.36)); b8 = np.convolve(lock[at0 + 20:at0 + 170].min(1), np.ones(8), "valid"); FIRST = at0 + 20 + int(b8.argmax())   # the palest eight frames of one row
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{(FIRST - 1) / 30 - .001:.4f}", "-i", glob.glob("one-offs/first-channel/*LOCK-P5*")[0], "-frames:v", "9", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50, 3)[1:9]; im, d = sheet(1330)
words(d, 10, 42, "1. Eight frames in a row, a quarter of a second")
for i, f in enumerate(F): put(im, br(f), 10 + i * 123, 62, 118, 118); print("frame", FIRST + i, "middle color", np.median(f.reshape(-1, 3), 0).astype(int), "stored", lock[FIRST + i].astype(int), "pixels more than 20 levels off:", int((np.abs(f - np.median(f.reshape(-1, 3), 0)).max(-1) > 20).sum()))
words(d, 10, 240, "2. One pixel for each: 24 of the 197 in row 111"); put(im, br(lock[FIRST - 8:FIRST + 16][None]), 10, 260, 984, 41); d.rectangle([10 + 8 * 41, 257, 10 + 16 * 41, 303], outline=ORANGE, width=5)
words(d, 10, 362, "3. All 49,342 frames, 197.4 to a row"); P = rows(lock, 197.36); h, w = P.shape[:2]; s = 900 / h; put(im, br(P), 140, 385, int(w * s), 900)
y, x = 385 + (ROW + .5) * s, 140 + (FIRST - at0) * s; d.rectangle([x - 5, y - 9, x + 8 * s + 5, y + 9], outline=ORANGE, width=5); words(d, 10, int(y) + 12, "111", ORANGE); save(im, "steps.png")
# 2. three lists with the same colours, and their likeness at every distance
T, R = lock.copy(), lock[rng.permutation(len(lock))]; e = np.r_[np.round(np.arange(0, len(lock) / 197.36) * 197.36).astype(int), len(lock)]
T = np.concatenate([np.roll(lock[i:j], rng.integers(0, max(1, j - i)), 0) for i, j in zip(e, e[1:])]); im, d = sheet(1000)
for k, (a, t, c) in enumerate(((lock, "as sent", ORANGE), (T, "rows turned", BLUE), (R, "random order", GREEN))): put(im, br(rows(a, 197.36)), 5 + k * 335, 60, 320, 404); words(d, 5 + k * 335, 42, t, c)
X, Y = lambda n: 90 + n * 2.2, lambda v: 830 - v * 330
for v in (0, .5): d.line([90, Y(v), 990, Y(v)], fill="#444444", width=2); words(d, 80, Y(v) + 12, f"{v:g}", DIM, 34, "rs")
for n in (100, 197, 300, 395): d.line([X(n), 892, X(n), 904], fill=DIM, width=3); words(d, X(n), 938, str(n), DIM, 34, "ms")
for a, c in ((R, GREEN), (T, BLUE), (lock, ORANGE)): v = curve(a.mean(1).astype(float), 410); d.line([(X(n), Y(v[n])) for n in range(20, 405)], fill=c, width=5); print("curve", c, round(v[197], 3), round(v[395], 3))
words(d, 90, 985, "distance in frames", DIM, 34); words(d, 90, 520, "likeness", DIM, 34); save(im, "rivals.png")
# 3. a whole picture (LOCK as posted in 2022) with frames repeated, dropped and lost
L = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(float); print("2022 picture", L.shape); L = L[:250, :250].reshape(-1, 3)
at = lambda f: L[np.minimum((np.arange(int(len(L) * 30 / f)) * f / 30 + 1e-9).astype(int), len(L) - 1)]
gone = np.sort(rng.choice(np.arange(3000, 60000), 60, replace=False)); few = np.delete(L, gone, 0)
S = [(L, 250, "complete, rows of 250"), (few, 250, "60 pixels lost, rows of 250"), (at(25), 250, "repeats in, rows of 250"), (at(25), 300, "repeats in, rows of 300"), (at(38), 250, "1 in 5 lost, rows of 250"), (at(38), 250 * 30 / 38, "1 in 5 lost, rows of 197.4")]
im, d = sheet(1600)
for k, (a, w, t) in enumerate(S):
    g = rows(a, w); s = min(440 / g.shape[0], 485 / g.shape[1]); x, y = 5 + k % 2 * 505, 50 + k // 2 * 530; words(d, x, y - 10, t, n=34); put(im, br(g), x, y, int(g.shape[1] * s), int(g.shape[0] * s))
save(im, "changed.png")
# 4. kinds of picture
sq = lambda a, w: a[:len(a) // w * w].reshape(-1, w, 3)
brill = np.asarray(Image.open("sources/community-wiki/docs/june_22_brill_composite.jpg").convert("RGB").resize((485, 485), Image.LANCZOS))
har = sq(np.concatenate([once(x, 14, 15) for x in load("one-offs/harvest.rgb")]), 700); bro = sq(np.concatenate([once(x, 23, 30) for x in load("series/brother-*.rgb")]), 512)[:512]
jal = sq(load("one-offs/jalvinsach.rgb")[0], 1000); moth = load("series/moth-0.rgb")[0]; stem = sq(load("one-offs/stem.rgb")[0], 1000)
m = moth[99 * 44 * 54:][:9801 * 6][::6][::-1]                # its second part: the whole chart, backwards, six frames to a colour
im, d = sheet(1600)
def fit(a, n=485): return np.asarray(Image.fromarray(np.asarray(a).clip(0, 255).astype(np.uint8)).resize((n, n), Image.LANCZOS))
for k, (a, t) in enumerate(((brill, "BRILL"), (fit(har), "HARVEST"), (fit(br(bro, 1.6)), "BROTHER"), (fit(br(jal[:, 375:625], 1.6)), "JALVINSACH, a quarter"), (fit(sq(m, 99)), "MOTH, color chart"), (fit(stem[:1000]), "STEM, 3D list in rows"))):
    x, y = 5 + k % 2 * 505, 50 + k // 2 * 530; words(d, x, y - 10, t); put(im, a, x, y, 485, 485)
save(im, "kinds.png")
