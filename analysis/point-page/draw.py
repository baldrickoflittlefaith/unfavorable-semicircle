"""The flat pictures of the POINT page.   nice PYTHON -B analysis/point-page/draw.py WORK > analysis/point-page/draw.txt      WORK holds clips.npz from read_clips.py
clip.png: the 44 colours of one clip, chosen among the saved ones and shown with the numbers of the community's picture, and its first two faces. sixteen.png: the larger face that begins with that clip, and the step from face to face. order.png: the larger faces in Remesh's order, and how many do not fit it or four others."""
import sys, numpy as np; sys.path[:0] = ["analysis/shorter-pages", "analysis/remesh-order", "analysis/point-source"]
from kit import *; import rule; from faces import load
W, O = sys.argv[1], "analysis/point-page/"; Z = np.load(W + "/clips.npz"); N, C = Z["N"], Z["C"]; X = load(); HAVE = dict(zip(N.tolist(), C))
FOUR = ["#5aa9ff", "#4fd39b", "#e0c23c", "#c79bff"]; keep = lambda im, n: (im.save(O + n, optimize=True), print(n, im.size))
# the clip: one that begins with a larger face (its number a multiple of 24), whose three clips are held, and whose 16 small faces lie most nearly in one plane, none of them folded
def side(P): q = P.reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; return np.linalg.norm(np.roll(q, -1, 1) - q, axis=2)
def run(n): return np.concatenate([HAVE[n], HAVE[n + 1], HAVE[n + 2]])[:96]
good = [n for n in HAVE if n % 24 == 0 and n + 1 in HAVE and n + 2 in HAVE]; 
def plain(n):      # how far the 16 faces stand out of their common plane, against their size; no small face folded over or narrow
    q = run(n).reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; x = q.reshape(-1, 3) - q.mean((0, 1)); u, s, v = np.linalg.svd(x, full_matrices=False); g = (q - q.mean((0, 1))) @ v[:2].T; a = np.roll(g, -1, 1) - g; b = np.roll(a, -1, 1); t = a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]; t = t * np.sign(t.sum()); return t.min() / (s[0] * s[1]) * 60 - s[2] / s[1]
n = max(good, key=plain); P = X[n * 44:n * 44 + 96]; S = HAVE[n].round().astype(int); A = X[n * 44:n * 44 + 44].astype(int); print('saved clip against the picture, largest difference', np.abs(S - A).max())
print("clip", n, "of", len(good), "that begin a larger face; larger face number", n * 44 // 96 + 1, "small faces", n * 44 // 6 + 1, "to", n * 44 // 6 + 16); print("saved clip", S.tolist()); print("picture   ", A.tolist())
def flat(q):   # places seen at right angles to the face
    m = q.mean(0); u, s, v = np.linalg.svd(q - m); return v[:2], m
im, d = sheet(1130); words(d, 20, 48, f"The 44 colors of POINT {n}", INK, 38)
for i in range(44):
    r, k = divmod(i, 24); x = 20 + k * 40 + k // 6 * 4; y = 72 + r * 76; d.rectangle([x, y, x + 36, y + 56], fill=tuple(A[i]))
    if i % 6 == 0: d.line([x, y + 65, x + min(6, 44 - i) * 40 - 5, y + 65], fill=ORANGE if i < 6 else BLUE if i < 12 else "#5a5a58", width=5)
for f, c in ((0, ORANGE), (1, BLUE)):
    y = 262 + f * 262; words(d, 20, y + 34, ("First" if f == 0 else "Second") + " six", c, 36)
    for i in range(6):
        v = A[f * 6 + i]; x = 20 + i * 162; ink = "#ffffff" if v @ [.3, .59, .11] < 130 else "#000000"; d.rectangle([x, y + 48, x + 150, y + 188], fill=tuple(v))
        for k in range(3): d.text((x + 75, y + 72 + k * 44), str(v[k]), font=font(38), fill=ink, anchor="mm")
        d.text((x + 75, y + 212), f"corner {(1, 2, 3, 3, 4, 1)[i]}", font=font(34), fill=c, anchor="mm")
q = A[:12].reshape(2, 6, 3)[:, [0, 1, 2, 4]].astype(float); ax, m = flat(q.reshape(-1, 3)); g = (q - m) @ ax.T; g = g if np.ptp(g[..., 0]) > np.ptp(g[..., 1]) else g[..., ::-1]; z = min(620 / np.ptp(g[..., 0]), 240 / np.ptp(g[..., 1])); g = (g - (g.min((0, 1)) + g.max((0, 1))) / 2) * z + [500, 960]; mid = g.reshape(-1, 2).mean(0)
for f, c in ((0, ORANGE), (1, BLUE)): d.polygon([tuple(p) for p in g[f]], outline=c, width=6)
for f, c in ((0, ORANGE), (1, BLUE)):
    for k in range(4): p = g[f, k]; t = p + (g[f].mean(0) - p) * 46 / np.linalg.norm(g[f].mean(0) - p); d.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8], fill=INK); d.text(tuple(t), str(k + 1), font=font(36), fill=c, anchor="mm")
words(d, 20, 822, "Both faces, joined from these numbers", INK, 36); keep(im, "clip.png"); print("sides of its first two faces, levels", side(A[:12].astype(float)).round(1).tolist())

q = P.reshape(-1, 6, 3)[:, [0, 1, 2, 4]]; ax, m = flat(q.reshape(-1, 3)); g = (q - m) @ ax.T; z = 410 / np.ptp(g, axis=(0, 1)).max(); g = (g - (g.min((0, 1)) + g.max((0, 1))) / 2) * z + [245, 350]; im, d = sheet(640); words(d, 14, 48, "One larger face", INK, 38)
for f in range(16): d.polygon([tuple(p) for p in g[f]], fill="#1c1c1b", outline=FOUR[f // 4], width=5)
for f in range(16): d.text(tuple(g[f].mean(0)), str(f + 1), font=font(38), fill=FOUR[f // 4], anchor="mm")
M = X[:len(X) // 6 * 6].reshape(-1, 6, 3)[:, [0, 1, 2, 4]].mean(1); s = np.linalg.norm(np.diff(M, axis=0), axis=1); v = [float(np.nanmedian(s[k::16])) for k in range(16)]; print("middle step after face 1 to 16", np.round(v, 1).tolist())
words(d, 520, 48, "Step to the next face", INK, 38); x0, y0, h = 590, 540, 34
for t in (0, 5, 10): d.line([x0, y0 - t * h, 985, y0 - t * h], fill="#333331", width=2); d.text((x0 - 12, y0 - t * h), str(t), font=font(34), fill=DIM, anchor="rm")
for k in range(16): d.rectangle([x0 + 6 + k * 24, y0 - v[k] * h, x0 + 24 + k * 24, y0], fill=ORANGE if k == 15 else FOUR[k // 4])
for k in (1, 4, 8, 12, 16): d.text((x0 + 15 + (k - 1) * 24, y0 + 28), str(k), font=font(34), fill=DIM, anchor="mm")
words(d, 520, 618, "after face number (levels)", DIM, 34); keep(im, "sixteen.png")

z = np.load(O + "recovered.npz"); G = X[:len(X) // 96 * 96].reshape(-1, 96, 3); full = np.isfinite(G).all((1, 2)); p = ((G.mean(1) - z["c"]) @ z["R"] / float(z["L"]) + .5) * 32; num = np.flatnonzero(full); p = p[full]
def near(T):   # the edge of the grid whose middle is nearest to each larger face, and its number in the order, as a share of the whole
    e = np.stack([p - .5 * np.eye(3)[k] for k in range(3)], 1); a = e.round().astype(int); D = np.linalg.norm(e - a, axis=2); k = D.argmin(1); b = a[np.arange(len(p)), k]; return T[k, b[:, 0], b[:, 1], b[:, 2]] / T.max()
im, d = sheet(1130); words(d, 20, 48, "2,650 larger faces, in the order sent", INK, 38); T = rule.rule("remesh", 5); t = near(T); d.rectangle([20, 72, 985, 512], outline="#3a3a38", width=2); print("nearest edge alone, no choice: within the last eighth of the list, share on edges of the last cuts", round(float((t[num > 2667 * 7 / 8] > .9).mean()), 3))
for a, b in zip(num, t): x, w = 24 + a / 2667 * 955, 508 - b * 432; d.ellipse([x - 2.5, w - 2.5, x + 2.5, w + 2.5], fill=BLUE)
words(d, 20, 556, "Up: place of the nearest edge in Remesh's list", DIM, 34); words(d, 20, 660, "Larger faces that do not fit, in %", INK, 38)
for j, (a, v) in enumerate((("Remesh's order", .23), ("Cuts in other order", 12.2), ("Cuts not at the end", 51.7), ("Row by row", 74.0), ("Shuffled", 91.7))):      # orders.txt, own fit; the best of five other orders of the cuts
    y = 690 + j * 84; words(d, 20, y + 46, a, INK, 34); d.rectangle([430, y + 8, 430 + max(4, v * 5.2), y + 62], fill=BLUE if j == 0 else ORANGE); words(d, 442 + v * 5.2, y + 48, f"{v:g}", INK, 34)
keep(im, "order.png")
