"""Pictures and clips for the wiki page LIMIT. After measure.py, from the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/limit-page/draw.py WORK   (numpy, scipy, matplotlib, Pillow; ffmpeg)
map-1.png and map-2.png: all sounds with the silence cut out. return.png: sounds 1 to 6 and 19 to 24 at their true distances. pair.png: sound 5 beside sound 23. twelve.png: sound 12 and the left of 16. copies.png: frames of two copies. The clips are quieter than the video, except 16, which is louder."""
import sys; sys.path[:0] = ["analysis/limit-page", "analysis/shorter-pages"]
from measure import *; from PIL import Image
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
W = sys.argv[1]; OUT = "analysis/limit-page/"; BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
T = [float(l.split()[0]) for l in ["774.80", "884.25", "904.25", "1051.10", "1073.50", "1251.40", "1412.75", "1421.60", "1439.05", "1465.75", "1476.55", "2181.15", "2573.45", "2627.05", "2634.35", "2657.75", "2752.90", "2828.15", "3092.05", "3201.45", "3221.45", "3368.30", "3390.70", "3568.65"]]
SND = {i: np.load(f"{W}/s{i}.npy", mmap_mode="r") for i in range(1, 25)}; M = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
def piece(t0, t1, c):
    y = np.zeros(int((t1 - t0) * R), np.float32)
    for i in range(1, 25):
        s = T[i - 1] - 1; a, b = max(t0, s), min(t1, s + len(SND[i]) / R)
        if b > a: j, k = int((a - t0) * R), int((a - s) * R); n = min(int((b - a) * R), len(y) - j, len(SND[i]) - k); y[j:j + n] = np.maximum(np.abs(y[j:j + n]), 0) * 0 + np.where(y[j:j + n] != 0, y[j:j + n], SND[i][k:k + n, c])
    return y
def spec(a, x, t0, top, n=2048, cols=1400, lo=-85, hi=-32):
    h = max(1, (len(x) - n) // cols); G = np.array([np.abs(np.fft.rfft(x[i:i + n] * np.hanning(n)))[:int(top * n / R) + 2] for i in range(0, len(x) - n, h)]).T * 4 / n
    a.imshow(20 * np.log10(G + 1e-7), origin="lower", aspect="auto", cmap=CM, vmin=lo, vmax=hi, extent=(t0 + n / 2 / R, t0 + n / 2 / R + G.shape[1] * h / R, 0, G.shape[0] * R / n), interpolation="antialiased"); a.set_ylim(0, top); a.set_xlim(t0, t0 + len(x) / R); a.tick_params(length=0)
def small(n, k=128):
    im = Image.open(OUT + n).convert("RGB"); big = Image.new("RGB", (im.width, im.height + 200), ORANGE); big.paste(im, (0, 0)); im.quantize(palette=big.quantize(k), dither=Image.Dither.NONE).save(OUT + n, optimize=True)
# 1. the whole sound without its silences
ROWS = [("Left, 1 to 6", 0, [(1, 0, 15.4), (2, 0, 15.1), (3, 0, 18.2), (4, 0, 15.4), (5, 0, 17.1), (6, 0, 15.7)], ORANGE), ("Left, 7 to 11", 0, [(7, 0, 6.3), (8, 0, 6.9), (9, 0, 14.9), (10, 0, 5.5), (11, 0, 4.9)], BLUE), ("Both sides, 12", 0, [(12, 0, 60)], ORANGE), ("Right, 13 to 15", 1, [(13, 0, 30.3), (14, 0, 4.1), (15, 0, 3.9)], BLUE), ("Right, 16 (three sounds)", 1, [(16, 0, 87.3)], BLUE), ("Left, 16 (one sound)", 0, [(16, 0, 87.3)], ORANGE), ("Right, 17 and 18", 1, [(17, 0, 65.8), (18, 0, 8.9)], BLUE), ("Left, 19 to 24", 0, [(19, 0, 15.4), (20, 0, 15.1), (21, 0, 18.2), (22, 0, 15.4), (23, 0, 17.1), (24, 0, 15.6)], ORANGE)]
F = [plt.subplots(4, 1, figsize=(10, 10.6), layout="constrained") for _ in range(2)]; ax = [*F[0][1], *F[1][1]]
for a, (title, c, L, col) in zip(ax, ROWS):
    xs, mk, p = [], [], 0.
    for i, u, v in L: xs += [np.asarray(SND[i][int((1 + u) * R):int((1 + v) * R), c]), np.zeros(int(1.2 * R), np.float32)]; mk.append((i, p, v - u)); p += v - u + 1.2
    x = np.concatenate(xs); spec(a, x, 0, 3000, lo=-85 if L[0][0] != 12 else -80, hi=-32 if L[0][0] != 12 else -22); a.set_ylim(0, 3900); a.set_yticks([0, 2000], ["0", "2,000 Hz" if a in (ax[0], ax[4]) else "2,000"]); a.set_xlim(0, p); a.set_xticks([q for _, q, _ in mk], [M(T[i - 1]) for i, _, _ in mk], ha="left", fontsize=22); a.set_title(title, loc="left", fontsize=25, color=INK, pad=38)
    if title.startswith("Left, 16"): mk = [(16, 9.45, 60.1)]; a.set_xticks([9.45], ["44:27"], ha="left", fontsize=22)
    for i, q, n in mk: a.plot([q, q + n], [3170, 3170], color=col, lw=4, solid_capstyle="butt"); a.text(q, 3260, str(i), color=col, fontsize=25, va="bottom")
    if L[0][0] == 13: ls = a.get_xticklabels(); ls[1].set_ha("right"); a.set_xticks([mk[0][1], mk[1][1], mk[2][1]], [M(T[12]), M(T[13]), ""], ha="left")
    if L[0][0] == 7: a.set_xticks([q for _, q, _ in mk], [M(T[i - 1]) for i, _, _ in mk], ha="left", fontsize=22)
for k in (0, 1): F[k][0].savefig(OUT + f"map-{k + 1}.png", dpi=100); plt.close(F[k][0]); small(f"map-{k + 1}.png")
# 2. the return at true distances
D = 2317.217; fig, ax = plt.subplots(2, 1, figsize=(10, 6.6), layout="constrained")
for a, t0, n, first in ((ax[0], 765, "First time: sounds 1 to 6", 1), (ax[1], 765 + D, "38 min 37.2 s later: sounds 19 to 24", 19)):
    spec(a, piece(t0, t0 + 505, 0), t0, 3000, cols=2400); a.set_ylim(0, 3900); a.set_yticks([0, 2000], ["0", "2,000 Hz" if a is ax[0] else "2,000"]); k = [m * 60 for m in range(int(t0 // 60) + 1, int((t0 + 505) // 60) + 1)]; a.set_xticks(k[::2], [M(q) for q in k[::2]]); a.set_title(n, loc="left", fontsize=25)
    for i in range(6): a.text(T[first - 1 + i], 3150, str(first + i), color=ORANGE, fontsize=25, va="bottom", ha="center" if i not in (1, 2, 3, 4) else ("right" if i in (1, 3) else "left"))
[a.tick_params(axis="x", pad=14) for a in ax]; fig.savefig(OUT + "return.png", dpi=100); plt.close(fig); small("return.png")
# 3. one pair close by, and 20 ms of both waves
fig = plt.figure(figsize=(10, 10.5), layout="constrained"); G = fig.add_gridspec(4, 1, height_ratios=[3, 3, 1.2, 1.2])
for r, (i, t) in enumerate(((5, 1073.5), (23, 1073.5 + D))): a = fig.add_subplot(G[r]); spec(a, piece(t - .3, t + 17.4, 0), t - .3, 3000); a.set_yticks([0, 1000, 2000], ["0", "1,000", "2,000 Hz"]); k = np.arange(np.ceil(t / 5) * 5, t + 17, 5); a.set_xticks(k, [M(q) for q in k]); a.set_title(f"Sound {i}", loc="left", fontsize=25, color=ORANGE)
for r, (i, t) in enumerate(((5, 1073.5), (23, 1073.5 + D))): a = fig.add_subplot(G[2 + r]); y = piece(t + 5, t + 5.05, 0); a.plot(np.arange(len(y)) / R * 1000, y, color=BLUE, lw=2.5); a.set_ylim(-.3, .3); a.set_yticks([]); a.set_xlim(0, 50); a.set_xticks([0, 25, 50] if r else [], ["0", "25", "50 ms"] if r else []); a.set_title(f"Wave of sound {i}, 5 seconds after its start", loc="left", fontsize=25); a.tick_params(length=0); [q.set_ha("right") for q in a.get_xticklabels()[-1:]]
fig.savefig(OUT + "pair.png", dpi=100); plt.close(fig); small("pair.png")
# 4. sound 12 and the left of 16
fig, ax = plt.subplots(2, 1, figsize=(10, 7), layout="constrained")
for a, t, n, lo, hi in ((ax[0], 2181.15, "Sound 12", -80, -22), (ax[1], 2667.2, "Left side of sound 16, 8 min 6 s later", -85, -32)):
    spec(a, piece(t, t + 60.1, 0), t, 2000, lo=lo, hi=hi); a.set_yticks([100, 1000, 2000], ["100", "1,000", "2,000 Hz" if a is ax[0] else "2,000"]); k = np.arange(np.ceil(t / 10) * 10, t + 60, 10); a.set_xticks(k[::2], [M(q) for q in k[::2]]); a.set_title(n, loc="left", fontsize=25, color=ORANGE)
    for s in (10.0, 16.7, 30.3, 44.65, 59.6): a.plot([t + s] * 2, [1860, 1990], color=ORANGE, lw=5)
fig.savefig(OUT + "twelve.png", dpi=100); plt.close(fig); small("twelve.png")
# 5. the frame in the two copies
from kit import sheet, put, words
A, B = frames(WEBM)[0].astype(float), frames(MP4).astype(float); im, d = sheet(330 + 60); top = max(A.max(), B.max())
for k, (f, n) in enumerate(((A, "WebM, all 100"), (B[30], "MP4, frame 31"), (B[80], "MP4, frame 81"))): put(im, f * 255 / top, k * 340, 60, 320, 320); words(d, k * 340, 44, n, n=34)
im.save(OUT + "copies.png", optimize=True)
def clip(n, parts, g):
    y = np.concatenate([q for t, s, c in parts for q in (piece(t, t + s, c) * g, np.zeros(int(.6 * R), np.float32))]); print(n, "highest", round(float(np.abs(y).max()), 2), "loudness %.1f dB" % dB((y ** 2).mean())); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", "96k", OUT + n], input=y.tobytes(), check=True)
clip("pair.mp3", ((1073.5, 17.1, 0), (1073.5 + D, 17.1, 0)), .9); clip("twelve.mp3", ((2181.15 + 27, 7, 0),), .22); clip("sixteen-left.mp3", ((2667.2 + 26, 9, 0),), .9); clip("sixteen-right.mp3", ((2690, 12, 1),), .9)
