"""The drawings on the Stabilitory Newing page, all from one real video, RATE. Run from the project folder:
nice python3 -B analysis/newing-page/draw.py
Bar heights come from viewer/composites/columns/rate.col, the frames from the video, the colour picture from analysis/sn-bars/pictures/."""
import subprocess, sys, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
sys.path.insert(0, "analysis/sn-bars")
from window import P, RULE, bounds, misses
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; O = "analysis/newing-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": DIM, "axes.edgecolor": DIM})
a = np.fromfile(P + "rate.col", np.uint8).reshape(50, -1).astype(int); pic = lambda k, w=128: a[k - 1][:a.shape[1] // w * w].reshape(-1, w)
FIRST, N = 3889, 8; ROW, COL = divmod(FIRST, 128); H = a[2, FIRST:FIRST + N]
raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", "one-offs/stabilitory-newing/RATE.webm", "-fps_mode", "passthrough", "-frames:v", str(FIRST + N), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50, 3)[FIRST:].copy(); assert ((F[:, :38, 2].mean(-1) >= 128).sum(1) == H).all(), "frames and heights disagree"
for f, h in zip(F, H): f[38 - h:38, 2] = (231, 102, 36)
show = lambda ax, im, **k: (ax.imshow(im, interpolation="nearest", **{"cmap": "gray", "vmin": 0, "vmax": 38, **k}), ax.axis("off"))

# 1. One frame, with bar 3 marked
fig = plt.figure(figsize=(10, 8.05)); x = fig.add_axes([.02, .02, .7, .7 * 10 / 8.05]); show(x, F[0]); x.set_xlim(-.5, 49.5)
h = H[0]; fig.text(.02, .95, f"Bar 3 is {h} pixels high. It can be 0 to 38", fontsize=28, color=ORANGE, va="center")
fig.text(.745, .30, "50 bars,\neach one\npixel wide", va="center"); fig.text(.745, .13, "Small gray\nmarks", va="center", color=DIM)
fig.savefig(O + "one-frame.png", dpi=100); plt.close()

# 2. Eight frames, eight heights, eight shades, and where they go
fig = plt.figure(figsize=(10, 12)); u = .96 / N; f = 10 / 12
fig.text(.02, .972, "Eight frames in a row (left part only)", va="center")
for k in range(N):
    x = fig.add_axes([.02 + k * u, .745, u * .92, .2]); show(x, F[k, :38, :10], aspect="auto")
    fig.text(.02 + (k + .46) * u, .722, str(H[k]), ha="center", va="center", color=ORANGE, fontsize=28)
    x = fig.add_axes([.02 + k * u, .565, u * .92, u * .92 * f]); show(x, H[k:k + 1, None]); x.add_patch(plt.Rectangle((-.5, -.5), 1, 1, fill=False, ec=DIM, lw=2))
fig.text(.02, .685, "Each height becomes a shade: 0 is black, 38 is white", va="center")
fig.text(.02, .528, f"The shades side by side, boxed, in row {ROW + 1} of the picture", va="center")
t, l, tall, wide = ROW - 12, COL - 28, 28, 64; x = fig.add_axes([.02, .015, .96, .49]); show(x, pic(3)[t:t + tall, l:l + wide], aspect="auto")
x.add_patch(plt.Rectangle((COL - l - .5, ROW - t - .5), N, 1, fill=False, ec=ORANGE, lw=5)); fig.savefig(O + "eight-frames.png", dpi=100); plt.close()

# 3. The picture filling up, row by row;   4. wrong widths and another bar
def four(name, panels):
    fig = plt.figure(figsize=(10, 11)); s = .47
    for i, (im, title) in enumerate(panels):
        x = fig.add_axes([.02 + (i % 2) * .49, .505 - (i // 2) * .5, s, s * 10 / 11]); x.imshow(im, cmap="gray", vmin=0, vmax=38, interpolation="nearest", aspect="auto"); x.set_xticks([]); x.set_yticks([]); [v.set(color="#55555a", lw=1.5) for v in x.spines.values()]
        x.set_title(title, loc="left", fontsize=24, pad=9)
    fig.savefig(O + name, dpi=100); plt.close()
def upto(r): im = np.stack([pic(3)] * 3, -1) / 38; im[r:] = np.array([38, 38, 46]) / 255; return im
four("filling.png", [(upto(8), "8 rows, 34 seconds"), (upto(32), "32 rows, 2:17"), (upto(64), "64 rows, 4:33"), (upto(128), "All 128 rows, 9:06")])
four("widths.png", [(pic(3), "Bar 3, 128 to a row"), (pic(3, 127), "Bar 3, 127 to a row"), (pic(3, 110), "Bar 3, 110 to a row"), (pic(2), "Bar 2, 128 to a row")])

# 5. One frame of hidden numbers, and the bars they make
L = bounds(a, RULE); X = np.zeros((51, a.shape[1]), bool)
for k, w in enumerate(RULE, 2): hit = L[w] == a[k - 1]; X[w] |= hit & (hit.sum(0) == 1)
b = a; good = ~misses(a, RULE).any(0) & X[8] & (b[7:14] == b[7]).all(0) & (b[7] >= 3) & (b[7] <= 10) & (b[6] >= b[7] + 6) & (b[14] >= b[7] + 4) & (b[2] >= 6) & (b[2] <= 37)
i = np.flatnonzero(good)[np.argmax(X[2:17][:, good].sum(0))]; print("frame for the rule:", i, "bars 2 to 16", a[1:16, i].tolist(), "numbers", L[2:17, i].tolist(), "known", X[2:17, i].astype(int).tolist())
fig, (p, q) = plt.subplots(2, 1, figsize=(10, 9)); fig.subplots_adjust(left=.02, right=.98, top=.94, bottom=.06, hspace=.28); K = np.arange(2, 17); tint = lambda k: BLUE if k == 3 else ORANGE if k == 8 else INK; reach = lambda k: BLUE if k in (3, 4) else ORANGE if 8 <= k <= 14 else None
for k in K:
    v = L[k, i]; e = X[k, i]; p.plot([k, k], [0, v], color="#3a3a40", lw=3, zorder=1); p.scatter(k, v, s=330, color=tint(k) if e else BG, edgecolor=tint(k), lw=3, zorder=3)
    if not e: p.annotate("", (k, v + 5.4), (k, v + 1.1), arrowprops=dict(arrowstyle="->", color=INK, lw=2.5))
    p.text(k, v + (1.6 if e else 5.6), str(v) + ("" if e else "+"), ha="center", va="bottom", fontsize=22, color=tint(k))
q.bar(K, a[1:16, i], color=[reach(k) or "#d8d8d5" for k in K], width=.86)
for k in K: q.text(k, a[k - 1, i] + .4, str(a[k - 1, i]), ha="center", va="bottom", fontsize=22, color=reach(k) or INK)
for x, t in ((p, "Hidden numbers 2 to 16, in one frame"), (q, "The bars they make")): x.set_xticks(K); x.set_yticks([]); x.set_xlim(1.4, 16.6); x.set_ylim(0, 27); x.tick_params(length=0, labelsize=22); x.set_title(t, loc="left", fontsize=27); [s.set_visible(False) for s in x.spines.values()]
fig.savefig(O + "smallest-of.png", dpi=100); plt.close()

# 6. The three picture numbers as bars 3, 8 and 19 show them, and the colour picture made from them
up = lambda k: np.clip(pic(k) / {3: 38, 8: 26, 19: 12}[k] * 38, 0, 38)
four("three-bars.png", [(up(3), "Bar 3, red"), (up(8), "Bar 8, green (brightened)"), (up(19), "Bar 19, blue (brightened)"), (np.asarray(Image.open("analysis/sn-bars/pictures/rate-colour-filled.png").convert("RGB")), "Together, partly estimated")])
