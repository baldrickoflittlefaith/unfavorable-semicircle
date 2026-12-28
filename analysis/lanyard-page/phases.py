"""LANYARD: the phases of the 1.9-second cycle, the clean loop, and the drawings of the second treatment. From the project folder:
  OMP_NUM_THREADS=1 nice PYTHON -B analysis/lanyard-page/phases.py MP4 > analysis/lanyard-page/phases.txt"""
import sys; sys.path[:0] = ["analysis/lanyard-page", "analysis/shorter-pages", "analysis/held-pictures"]
from course import *
from kit import *
G = "analysis/lanyard-page/"; b, K = pictures(sys.argv[1]); P = b[K]; A, B, T, N = 98, 258, 19.25, 20
near = lambda p, q: np.abs((p - q + .5) % 1 - .5)
co = np.polyfit([48, 145, 242], [17.82, 19.00, 19.74], 2); whole = np.r_[0, np.cumsum(1 / np.polyval(co, np.arange(290) + .5))]
def test(ph, use):
    """error of each picture of the straight part, predicted from the pictures of OTHER cycles at the same twentieth"""
    cyc = np.floor(ph).astype(int); o = []
    for i in range(A, B): j = [k for k in use if cyc[k] != cyc[i] and near(ph[k], ph[i]) < .5 / N]; o.append(np.abs(P[i] - P[j].mean(0)).mean() if j else np.nan)
    return np.nanmean(o)
line = np.arange(291) / T; S = np.arange(A, B)
print("error of a predicted picture, straight part: from its own cycles", round(test(line, S), 2), "| from the whole film with the bent track", round(test(whole, np.arange(291)), 2), "| average of all", round(float(np.mean([np.abs(P[i] - P[np.r_[A:max(A, i - 9), min(B, i + 9):B]].mean(0)).mean() for i in S])), 2), "| one picture 77 away", round(float(np.abs(P[A:B - 77] - P[A + 77:B]).mean()), 2))
wrong = [(round(float(test(np.arange(291) / q, S)), 2), round(float(q), 2)) for q in np.arange(14, 26, .25) if abs(q - T) > .5]; print("  wrong periods, best three:", sorted(wrong)[:3])
f = (np.arange(A, B) - A) / T % 1; print("different phases in the straight part:", len(set((f * 1e6).round().astype(int) // 100)), "| pictures per phase:", len(S) / 77)
bins = np.floor(((np.arange(A, B) - A) / T % 1) * N + 1e-9).astype(int); L = np.array([P[A:B][bins == j].mean(0) for j in range(N)]); n = np.bincount(bins); M = P[A:B].mean(0); print("pictures in each twentieth:", n.tolist())
half = np.floor((np.arange(A, B) - A) / T).astype(int) % 2; h = [np.array([P[A:B][(bins == j) & (half == s)].mean(0) for j in range(N)]) - P[A:B][half == s].mean(0) for s in (0, 1)]; print("odd against even cycles, likeness of the 20 phases less the average:", round(like(h[0].ravel(), h[1].ravel()), 3))
V = (L - M).reshape(N, -1); F = np.abs(np.fft.rfft(V, axis=0)) ** 2; print("share of the loop's change by swings in a cycle, 1 to 10:", (F[1:].sum(1) / F[1:].sum() * 100).round(1).tolist())
d = np.abs(L[:, None] - L[None]).mean((2, 3)); print("difference between neighbouring phases", np.round([d[j, (j + 1) % N] for j in range(N)], 1).tolist(), "| largest between any two", d.max().round(1))
q = L[:, 16:21, 17:24].mean((1, 2)); print("grey patch left of the middle (rows 16 to 20, columns 17 to 23), brightness in the 20 steps, four to a line:"); [print("   ", q[i:i + 4].round(0)) for i in range(0, 20, 4)]
def out(im, n, c=0): (im.convert("P", palette=Image.ADAPTIVE, colors=c) if c else im).save(G + n, optimize=True); print(n, im.size)
# the sheet: a row is a fifth of the cycle
im, dr = sheet(5 * 242 + 66); words(dr, 0, 40, "One cycle of 1.9 seconds, row by row", n=36)
for j in range(N):
    x, y = 8 + (j % 4) * 250, 60 + j // 4 * 242; put(im, L[j], x, y, 232, 232); words(dr, x + 8, y + 222, f"{j + 1}", ORANGE, 34)
out(im, "phases.png")
# where the picture changes with each rhythm
W = np.fft.fft(L - M, axis=0); slow, fast = 2 * np.abs(W[1]) / N, 2 * np.abs(W[5]) / N; im, dr = sheet(560); 
for i, (q, t) in enumerate(((slow, "Once in a cycle"), (fast, "Five times in a cycle"))): put(im, q * 255 / 45, i * 510, 60, 490, 490); words(dr, i * 510, 44, t, n=34)
print("largest swing of a pixel, levels: slow", slow.max().round(1), "fast", fast.max().round(1)); out(im, "swings.png")
# the loop: stored, averaged, and the change
fr = []
for i in range(77):
    im, dr = sheet(376); j = int((i / T % 1) * N)
    for k, (q, t) in enumerate(((P[A + i], "As stored"), (L[j], "Averaged"), ((L[j] - M) * 4 + 128, "Change × 4"))): put(im, q, k * 340, 56, 320, 320); words(dr, k * 340, 42, t, n=36)
    fr.append(im)
fr[0].save(G + "loop.webp", save_all=True, append_images=fr[1:], duration=100, loop=0, quality=60, method=4); print("loop.webp", len(fr), "pictures")
# the distances, in frames
E = excess(b[14:]); c = np.array([np.diagonal(E, L).mean() for L in range(1, 201)]); im, dr = sheet(560); X = lambda L: 20 + L * 4.8; Y = lambda v: 290 + v * 85; words(dr, 0, 40, "Likeness of frames by their distance", n=36)
dr.line([X(0), Y(0), X(200), Y(0)], fill=DIM, width=2); dr.line([(X(L), Y(c[L - 1])) for L in range(8, 201)], fill=INK, width=3)
for L, t, col in ((28.9, "29", ORANGE), (57.8, "58", ORANGE), (115.5, "115", ORANGE), (144.4, "144", ORANGE), (80, "80", BLUE), (160, "160", BLUE)): dr.line([X(L), 90, X(L), 480], fill=col, width=3); words(dr, X(L), 84, t, col, 34, "ms")
for L in (0, 50, 100, 150, 200): dr.text((min(X(L), 960), 500), f"{L}", font=font(34), fill=DIM, anchor="ma")
out(im, "distances.png")
