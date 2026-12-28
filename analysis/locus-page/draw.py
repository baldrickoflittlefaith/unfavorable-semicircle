"""The flat pictures of the LOCUS page, 1,000 pixels wide, with letters that can be read on a phone.
nice python3 -B analysis/locus-page/draw.py PAGE_WORK ORDER_WORK STEPS_WORK    from the project folder
PAGE_WORK: w.npz (check.py). ORDER_WORK: the folder of analysis/remesh-order/run.sh. STEPS_WORK: that of analysis/blender-steps/run.sh. figures.py drew the older versions."""
import sys; sys.path[:0] = ["analysis/remesh-order"]
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, fit, rule; from scipy import ndimage as N; from PIL import Image
W, R, T = [a + "/" for a in sys.argv[1:4]]; O = "analysis/locus-page/"; BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff9d3c"; RGB = ["#ef5b5b", "#4fc07a", "#5b9cf5"]
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 34, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#666", "axes.spines.top": False, "axes.spines.right": False})
fg = lambda h, *a, **k: plt.subplots(*a, figsize=(1000 / 72, h / 72), **k)
def out(f, n): f.savefig(O + n, dpi=72); plt.close(f); print(n)
Z = np.load(W + "w.npz"); S, Q, c, M, C = Z["S"], Z["Q"], Z["c"], Z["M"], Z["C"]; S = S[~np.isnan(S[:, 0])]; raw = lambda i: np.fromfile(f"viewer/composites/series/locus-{i}.rgb", np.uint8).reshape(-1, 3)

# what averaging gives, measured: the difference between copies, and between two halves of the eight
B = np.stack([(C[k] - M[k][3]) @ np.linalg.inv(M[k][:3]) for k in range(8)]); B = B[:, ~np.isnan(B).any((0, 2))]; rms = lambda x: float(np.sqrt(((x - x.mean(0)) ** 2).sum(1).mean()))
one = np.mean([rms(B[i] - B[j]) for i in range(8) for j in range(i)]) / 2 ** .5
print("error of a square's middle, levels, three directions together: one copy %.2f | average of eight, from halves 1-4 against 5-8 %.2f, from the two hands %.2f | places %d" % (one, rms(B[:4].mean(0) - B[4:].mean(0)) / 2, rms(B[[0, 3, 5, 6]].mean(0) - B[[1, 2, 4, 7]].mean(0)) / 2, B.shape[1]))

a = raw(0); f, x = fg(560, 1, 1); x.set_position([0, 0, 1, 1]); x.axis("off"); x.set_xlim(0, 1000); x.set_ylim(560, 0)      # two squares in a row, as colours
for r in range(2):
    s = 6 * 9000 + 1 + 6 * r; x.text(8, 22 + 285 * r, f"Frames {s:,} to {s + 5:,}: square {(s - 1) // 6 + 1:,}", va="center")
    for i in range(6):
        v = a[s + i]; x.add_patch(plt.Rectangle((166.6 * i + 4, 52 + 285 * r), 158, 212, color=v / 255)); [x.text(166.6 * i + 83, 90 + 285 * r + 66 * j, str(v[j]), ha="center", va="center", color=INK if v.mean() < 140 else BG) for j in range(3)]
    print(s, a[s:s + 6].tolist())
out(f, "frames.png")

def pairs(file, name):      # the squared difference between two of the six frames that separate copies agree on, from the tables of analysis/slim-order
    L = open("analysis/slim-order/" + file).read().split("\n"); i = L.index(name); return L[i + 1].split()[1:], np.array([float(v) for v in L[i + 3].split()[2:]])
K2, w = pairs("hands.txt", "LOCUS, places 2 and 5 exchanged in the mirrored copies"); _, h = pairs("locus.txt", "OUR TEST HELD (one colour six times, encoded by us)"); lv = lambda v: np.sqrt(np.maximum(v, 0)); print("difference by pair, levels:", dict(zip(K2, lv(w).round(2).tolist())), "| held color at most %.2f" % lv(h).max())
f, x = fg(620, 1, 1); u = np.arange(15); x.bar(u, lv(w), .68, color=[ORANGE if k in ("3-4", "1-6") else BLUE for k in K2]); x.plot(u, lv(h), "o", c=INK, ms=11); x.set_xticks(u, [k.replace("-", "–") for k in K2], fontsize=32, rotation=90, color=INK); x.set_yticks([0, .2, .4]); x.set_ylabel("Difference, levels"); x.set_xlim(-.6, 14.6)
x.set_ylim(0, .44); f.text(.13, .945, "Same corner", color=ORANGE, va="center"); f.text(.38, .945, "Other pairs", color=BLUE, va="center"); f.text(.62, .945, "Dots: held color", va="center"); plt.subplots_adjust(left=.125, right=.995, top=.88, bottom=.15); out(f, "squares.png")

s = slice(60000, 66000, 30); A, D = C[0][s], C[1][s]; back = (D - M[1][3]) @ np.linalg.inv(M[1][:3]); t = np.arange(60000, 66000, 30) / 1000; f, x = fg(1120, 3, 1, sharex=True)
for k, (y, nm) in enumerate(((A, "Copy 1: LOCUS 0"), (D, "Copy 2: LOCUS 2, the same squares"), (back, "Copy 2 turned back (dots) on copy 1 (lines)"))):
    for j in range(3): x[k].plot(t, A[:, j] if k == 2 else y[:, j], c=RGB[j], lw=3); k == 2 and x[k].plot(t, y[:, j], ".", c=INK, ms=7)
    x[k].set_title(nm, loc="left", fontsize=36); x[k].set_ylim(0, 225); x[k].set_yticks([100, 200]); x[k].set_xlim(60, 66); x[k].set_xticks([60, 61, 62, 63, 64, 65])
x[2].set_xlabel("Place in the list, thousands of squares"); plt.subplots_adjust(left=.085, right=.985, top=.945, bottom=.1, hspace=.3); out(f, "copies-in-time.png")

def xray(q, u, v, title, size=490, sc=3.2):
    u, v = u - (u.min() + u.max()) / 2, v - (v.min() + v.max()) / 2; H = N.gaussian_filter(np.histogram2d(-v * sc, u * sc, size, [[-size / 2, size / 2]] * 2)[0], 2.2); q.imshow((H / np.percentile(H[H > 1e-3], 99.6)).clip(0, 1), cmap="gray"); q.set_title(title, fontsize=36, pad=10); q.axis("off")
P = (S - c) @ Q.T; f, x = fg(560, 1, 2); xray(x[0], S[:, 0], S[:, 1], "As posted"); xray(x[1], P[:, 1], P[:, 0], "Along the grid"); plt.subplots_adjust(left=0, right=1, top=.89, bottom=0, wspace=.02); out(f, "tilt.png")

L = np.moveaxis(np.load("analysis/locus-grid/work/cells.npy"), 1, 0); L = [q for q in L if (q >= 10).any()]; print("slices", len(L), "cubes with 10 or more", sum(int((q >= 10).sum()) for q in L)); f, x = fg(1000, 4, 5)
for k, q in enumerate(x.flat): q.axis("off"); q.imshow((L[k] / 80).clip(0, 1).T[::-1], cmap="gray", vmin=0, vmax=1, interpolation="nearest"); q.set_title(str(k + 1), fontsize=36, pad=4)
plt.subplots_adjust(left=.005, right=.995, top=.95, bottom=.005, wspace=.05, hspace=.24); out(f, "slices.png")

p = np.load(R + "locus-7-remesh.npz")["p"]; m = fit.put(fit.load(R[:-1], "locus").mean(1), p, 7); K = rule.remesh(7); Kn = K.max() + 1; i = np.arange(0, len(m), 25)      # the order
def near(E, m):
    g = [np.round(m - .5 * np.eye(3)[d]).astype(int).clip(0, 127) for d in range(3)]; d = np.argmin([((m - g[b] - .5 * np.eye(3)[b]) ** 2).sum(1) for b in range(3)], 0); h = np.array(g)[d, np.arange(len(m))]; return E[d, h[:, 0], h[:, 1], h[:, 2]]
f, x = fg(1300, 2, 1); x[0].plot(i / 1000, near(rule.rule("sweep", 7), m[i]) / Kn * 100, ".", ms=3, c=ORANGE); x[0].plot(i / 1000, near(K, m[i]) / Kn * 100, ".", ms=4, c=BLUE); x[0].set(xlim=(0, 262), ylim=(0, 101), xlabel="Place in LOCUS's list, thousands", ylabel="Place in the order, %")
x[0].text(4, 113, "Remesh's order", color=BLUE, va="center"); x[0].text(135, 113, "Plain rows", color=ORANGE, va="center")
v = [("Remesh's order", 98.5), ("Planes exchanged", 83.6), ("Boxes, no planes", 46.3), ("Shuffled in runs of 64", 41.6), ("Plain rows", 5.6), ("Shuffled", .7)][::-1]; x[1].barh(range(6), [b for _, b in v], color=["#777"] * 5 + [BLUE]); x[1].set_yticks(range(6), [q for q, _ in v], color=INK); x[1].set_xticks([]); x[1].spines[["bottom", "left"]].set_visible(False); x[1].tick_params(length=0); x[1].set_xlim(0, 118)
[x[1].text(b + 2, k, "%.1f%%" % b, va="center") for k, (_, b) in enumerate(v)]; x[1].set_title("Squares in order", loc="left", fontsize=36, pad=6); x[0].set_position([.125, .54, .85, .385]); x[1].set_position([.385, .01, .6, .385]); out(f, "order.png")

Nz = np.load(R + "noise.npz")["mid"]; rg = np.random.default_rng(3); H = 158.11 / 128                                                                        # the small cubes laid on each other
def lay(P): P = P.astype(float).mean(1); return P + rg.multivariate_normal(np.zeros(3), Nz, len(P)) / H
q = np.load(R + "coral-SMOOTH.npz"); one = lay((q["P"] - q["org"]) / float(q["side"]) * 128); G4 = [("LOCUS", m), ("Remesh once", one), ("Remesh twice", lay(np.load(T + "lg-1-BLOCKS-none-SMOOTH.npz")["P"])), ("Solidify between", lay(np.load(T + "l2-1-0.4_0.npz")["P"]))]
f, x = fg(1130, 2, 2)
for y, (nm, u) in zip(x.flat, G4):
    u = u / 4; h = sum(np.histogram2d(u[:, b] % 1, u[:, e] % 1, 24, ((0, 1), (0, 1)))[0] for b, e in ((0, 1), (1, 2), (2, 0))); h /= h.mean(); y.imshow(h.T, origin="lower", cmap="gray", vmin=0, vmax=2.5, interpolation="nearest"); y.set_xticks([]); y.set_yticks([]); y.set_title(nm, fontsize=36, pad=8); print(nm, len(u), "least and most, times even: %.2f %.2f" % (h.min(), h.max()))
plt.subplots_adjust(left=.02, right=.98, top=.95, bottom=.01, wspace=.02, hspace=.13); out(f, "clumps.png")

im = Image.open("analysis/locus-gaps/black-frames.png").convert("RGB"); g = np.asarray(im).astype(int); dark = (g.max(2) < 250); col = np.flatnonzero(dark[90:140].mean(0) > .9); row = np.flatnonzero(dark[:, 330:420].mean(1) > .9); runs = lambda i: [(r[0], r[-1] + 1) for r in np.split(i, np.flatnonzero(np.diff(i) > 1) + 1) if len(r) > 60]; X, Y = runs(col), runs(row); print("panels of black-frames.png", X, Y)
f, x = fg(730, 2, 3); names = ["Last color", "First black", "Next black"]                                    # the same panels as in analysis/locus-gaps, larger and on the wiki's dark ground
for i, (u, v) in enumerate(Y):
    for j, k in enumerate((0, 1, 2)): y = x[i, j]; y.imshow(im.crop((X[k][0], u, X[k][1], v)), interpolation="nearest"); y.set_xticks([]); y.set_yticks([]); [q.set_visible(True) for q in y.spines.values()]; i == 0 and y.set_title(names[j], fontsize=34, pad=8); j == 0 and y.set_ylabel(("VP8", "H.264")[i], fontsize=34)
plt.subplots_adjust(left=.07, right=.995, top=.92, bottom=.01, wspace=.03, hspace=.04); out(f, "black-frames.png")
