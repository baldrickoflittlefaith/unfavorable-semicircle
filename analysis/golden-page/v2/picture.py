"""GOLDEN's picture, repeated from the words of its wiki page and the two videos alone (25 December 2026).
Shares no code with the older programs. Rows and columns are counted from 0.
   python3 -B analysis/golden-page/v2/picture.py WORKFOLDER      (numpy, scipy, ffmpeg; under 2 GB)
WORKFOLDER keeps the frame colours read from the videos."""
import glob, os, subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter1d
W = sys.argv[1]; N = 769
def colours(path):
    """one average colour a frame"""
    keep = os.path.join(W, os.path.basename(path) + ".npy")
    if os.path.exists(keep): return np.load(keep)
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip().split(",")
    n = int(q[0]) * int(q[1]) * 3; out = []
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    while b := p.stdout.read(n * 512): out.append(np.frombuffer(b, np.uint8).reshape(-1, n // 3, 3).mean(1))
    a = np.concatenate(out).astype(np.float32); np.save(keep, a); return a
g = colours(glob.glob("one-offs/second-channel/*GOLDEN*.webm")[0])
print("== size\nframes", len(g), "| root", len(g) ** .5)
b = g.mean(1); b = b - b.mean(); f = np.fft.rfft(b, 2 ** 21); ac = np.fft.irfft(abs(f) ** 2)[:1601] / (b @ b)
k = np.arange(300, 1101); o = k[np.argsort(-ac[k])][:4]; print("likeness of frames K apart, K 300 to 1,100: best", [(int(i), round(float(ac[i]), 3)) for i in o], "| middle %.3f" % np.median(ac[k]))
G = g.reshape(N, N, 3); Y, X = np.mgrid[:N, :N]; S = (Y % 2 == 1) & (X % 2 == 1)

print("\n== weave: share of pixels (%) with a colour within 16 of 128, by (row, column) even or odd: ee, eo, oe, oo")
m = (abs(G - 128) <= 16).any(2); full = (G >= 231).any(2)
P = {"top left": (0, 376, 0, 384), "top right": (0, 376, 385, 769), "bottom left": (385, 673, 0, 384), "bottom right to 559": (385, 560, 385, 769), "bottom right from 560": (560, 673, 385, 769), "strip left": (673, 769, 0, 384), "strip right": (673, 769, 385, 769)}
for n, (t, e, l, r) in P.items():
    q = lambda M: [round(100 * float(M[t:e, l:r][(Y[t:e, l:r] % 2 == i) & (X[t:e, l:r] % 2 == j)].mean()), 1) for i in (0, 1) for j in (0, 1)]
    print(f"  {n:22} 128: {q(m)}   255: {q(full)}   lit (over 20): {q(G.max(2) > 20)}")
lit = G.max(2) > 20; print("lit pixels in rows 374 to 387:", {int(r): int(lit[r].sum()) for r in range(374, 388)}); print("lit pixels in columns 382 to 387, rows 0 to 672:", [int(lit[:673, c].sum()) for c in range(382, 388)])

d = np.concatenate([colours(glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*DUAL {i}-*.webm")[0]) for i in range(10)])
print("\n== DUAL\nframes of its ten videos joined", len(d), "= 2 x", len(d) / 2, "| largest difference inside pairs beginning at frame 0 / 1: middle %.2f / %.2f" % tuple(np.median(abs(d[s:-1:2][:591000] - d[s + 1::2][:591000]).max(1)) for s in (0, 1)))
D = d[np.minimum(np.arange(N * N) * 2 + 1, len(d) - 1)].reshape(N, N, 3)
gg = G.reshape(-1, 3); dd = D.reshape(-1, 3); far = (abs(gg - np.roll(gg, 1, 0)).max(1) > 40) & (abs(gg - np.roll(gg, -1, 0)).max(1) > 40) & (np.ptp(gg, axis=1) > 40); at = np.flatnonzero(far)
def pts(s): h = at[abs(gg[at] - dd[(at - s) % len(dd)]).max(1) <= 6]; return len(h), len(np.unique(h // N)), h
n, r, h = pts(0); rng = np.random.default_rng(7); w = [pts(int(s))[:2] for s in rng.integers(2000, N * N - 2000, 2000)]
print("points: colourful, unlike both neighbours by over 40, within 6 of DUAL:", n, "in rows", r, "| on odd rows and columns %.2f" % ((h // N % 2 == 1) & (h % N % 2 == 1)).mean(), "| 2,000 other places: rows at most", max(q[1] for q in w), "points in the middle", np.median([q[0] for q in w]))
hy, hx = h // N, h % N; print("points by part:", {n: int(((hy >= t) & (hy < e) & (hx >= l) & (hx < r)).sum()) for n, (t, e, l, r) in P.items()}, "| in rows 19 to 121, columns 489 to 614:", int(((hy >= 19) & (hy <= 121) & (hx >= 489) & (hx <= 614)).sum()))

A = G[0:104:2, 643:769:2]; best = []
for t in range(N - 103):
    for c in range(N - 125): best.append((float(abs(D[t:t + 52:2, c:c + 126:2] - A[:26]).mean()), t, c))
best.sort(); _, t, c = best[0]; print("rectangle, even rows 0-102, odd columns 643-767: best of", len(best), "places by its upper half: row %d column %d, difference %.2f; lower half there %.2f; middle of all places %.1f" % (t, c, best[0][0], abs(D[t + 52:t + 104:2, c:c + 126:2] - A[26:]).mean(), np.median([q[0] for q in best])))

C = np.array([(128, 0, 0), (95, 96, 32), (255, 1, 1), (192, 127, 64)], float); y, x = np.meshgrid(np.arange(1, 376, 2), np.arange(387, 769, 2), indexing="ij"); p = G[y, x]; dist = abs(p[..., None, :] - C).max(-1); kind = np.where(dist.min(-1) <= 24, dist.argmin(-1), -1)
u = np.flatnonzero((kind >= 0).mean(1) > .3) * 2 + 1; print("stripes: odd rows of the top right in which over 30% of the odd columns have one of the four colours:", len(u), "from", u.min(), "to", u.max())
def rule(dy=0, flip=True): q = D[(y + dy) % N, 1152 - x if flip else x]; r_, g_, b_ = np.moveaxis(q, -1, 0); k_ = np.where(g_ < 160, -1, 2 * (g_ >= 224) + (b_ + (g_ - r_) / 2 >= 160)); ok = (kind >= 0) & np.isin(y, u); return float((k_ == kind)[ok].mean()), int(ok.sum())
print("  rule on DUAL flipped (column 1152 - x): %.3f of %d lit | not flipped %.3f | one row away %.3f %.3f | best 2 to 100 rows away %.3f" % (*rule(), rule(0, False)[0], rule(1)[0], rule(-1)[0], max(rule(s * k)[0] for k in range(2, 101) for s in (1, -1))))

print("\n== strip"); y, x = np.nonzero(~S & (Y >= 676) & lit & (G.max(2) < 200)); dots = G[y, x]
Q = np.array([(128, 0, 0), (128, 0, 128), (128, 128, 128), (128, 128, 0)], float); kk = abs(dots[:, None] - Q).max(-1); good = kk.min(1) <= 24; y, x, kk = y[good], x[good], kk[good].argmin(1); print("dark dots of the first picture in rows 676 to 768 with one of four colours", len(y), np.bincount(kk).tolist())
def guess(dy, flip=False):
    src = D[(y + dy) % N, N - 1 - x if flip else x]; rr = np.random.default_rng(1).permutation(len(y))[:2500]; good = 0
    for i in rr: q = abs(src - src[i]).sum(1); q[y == y[i]] = 1e9; good += np.bincount(kk[np.argpartition(q, 5)[:5]], minlength=4).argmax() == kk[i]
    return good / len(rr)
print("colour guessed from the 5 dots of other rows with the most similar colour in DUAL: in place %.3f | flipped %.3f | rows away" % (guess(0), guess(0, True)), {s: round(guess(s), 3) for s in (-4, -2, -1, 1, 2, 4)})
hi = (G.max(2) >= 200).astype(float); cor = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
def join(row, c, k=8, s=0): return cor(gaussian_filter(hi[row - k:row, c].mean(0), 3), gaussian_filter(np.roll(hi[row:row + k, c].mean(0), s), 3))
for n, c, in (("left", slice(0, 384)), ("right", slice(385, 769))): print(n, "half: likeness of 8 rows above and 8 below row 673: %.2f, row 675: %.2f | inside the panel (rows 580 to 650), middle %.2f | sideways shifts that do as well at 673: %.2f" % (join(673, c), join(675, c), np.median([join(r, c) for r in range(580, 651)]), np.mean([join(673, c, s=s) >= join(673, c) for s in range(20, 361)])))
for r in range(668, 681): print("  row", r, "| dots of strip colours, left %.3f right %.3f | bright left %.3f right %.3f" % (*[float((abs(G[r, c][:, None] - Q).max(-1).min(1) <= 24).mean()) for c in (slice(0, 384), slice(385, 769))], float(hi[r, :384].mean()), float(hi[r, 385:].mean())))
wt = (G.min(2) >= 200).astype(float)[676:768, 0:400]; den = lambda a: gaussian_filter(a.astype(float), (1.2, 4)); a, b = den(wt[0::2]), den(wt[1::2]); print("white dots, columns 0 to 399: even against odd rows %.2f | even against even %.2f, odd against odd %.2f" % (cor(a, b), cor(den(wt[0::4]), den(wt[2::4])), cor(den(wt[1::4]), den(wt[3::4]))))
v = [(cor(a[:, max(0, s):400 + min(0, s)], b[:, max(0, -s):400 - max(0, s)]), s) for s in range(-50, 51)]; print("  odd rows moved right by s columns: best", [(s, round(z, 2)) for z, s in sorted(v)[::-1][:3]])

print("\n== line of text"); T = G[360:371, 385:769]; grey = (np.ptp(T, axis=2) <= 12) & (T.max(2) >= 16); print("grey marks by row 360 to 370:", grey.sum(1).tolist(), "| first and last column", int(np.flatnonzero(grey.any(0))[0] + 385), int(np.flatnonzero(grey.any(0))[-1] + 385))
v = T.mean(2) * grey; v = v - v.mean(1, keepdims=True); ac = [(cor(v[:, s:], v[:, :-s]), s) for s in range(8, 200)]; print("repeats after columns:", [(s, round(z, 2)) for z, s in sorted(ac)[::-1][:4]])
P22 = os.path.join("sources", "community-wiki", "docs", "june_22_GOLDEN_version.png")
from PIL import Image
V = np.asarray(Image.open(P22).convert("RGB")).astype(float); e = abs(np.rint(G) - V).max(2); q = e > 16; yy, xx = np.nonzero(q); print("\n== copy of 2022\npixels over 16 levels from the video:", int(q.sum()), "in rows", yy.min(), yy.max(), "columns", xx.min(), xx.max(), "| largest elsewhere", e[~q].max(), "| of these pixels dark (20 or less) in the video", int((G.max(2)[q] <= 20).sum()))
R = V[0:104:2, 643:769:2]; print("rectangle: difference from DUAL, copy %.2f, GOLDEN's video %.2f" % (abs(D[19:123:2, 489:615:2] - R).mean(), abs(D[19:123:2, 489:615:2] - A).mean()))
