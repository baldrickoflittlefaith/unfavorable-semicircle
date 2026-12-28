"""Pictures and clips for the wiki page WINGSET. From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/wingset-page/draw.py   (numpy, scipy, matplotlib, Pillow; ffmpeg)
frames.png: one real frame from the middle of each of the 43 stretches. map.png: the whole sound. lines.png: the tone and its faint lines. The mp3 files are at 0.4 of the volume."""
import sys; sys.path[:0] = ["analysis/wingset-page", "analysis/shorter-pages"]
from measure import *; from kit import sheet, put, words, font, DIM as KD, ORANGE as KO; from PIL import Image
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; OUT = "analysis/wingset-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
p = np.frombuffer(ff("WINGSET-*", "-map", "0:v", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, 16, 16, 3); s = p[:, 9:12, 3:6].mean((1, 2, 3)); e = np.r_[0, np.flatnonzero(np.diff(s > 224)) + 1, len(p)]
im, d = sheet(7 * 178 - 6)
for i, (a, b) in enumerate(zip(e, e[1:])): X, Y = i % 7 * 145, i // 7 * 178; put(im, p[(a + b) // 2], X, Y + 40, 128, 128); words(d, X, Y + 33, f"{a / 30 // 60:.0f}:{a / 30 % 60:04.1f}", KO if i % 2 else KD, 34)
im.save(OUT + "frames.png", optimize=True)
x = snd("WINGSET-*")[:, 0]; S = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
def spec(a, t0, t1, top, n, h, lo, hi):
    y = np.r_[np.zeros(n), x, np.zeros(R * 10)][int(t0 * R) + n // 2:int(t1 * R) + n + n // 2]; G = np.array([np.abs(np.fft.rfft(y[i:i + n] * np.hanning(n)))[:int(top * n / R) + 2] for i in range(0, len(y) - n, h)]).T * 4 / n
    a.imshow(db(G + 1e-7), origin="lower", aspect="auto", cmap=CM, vmin=lo, vmax=hi, extent=(t0, t0 + G.shape[1] * h / R, 0, G.shape[0] * R / n), interpolation="antialiased"); a.set_xlim(t0, t1); a.set_ylim(0, top); a.tick_params(length=0)
fig, ax = plt.subplots(5, 1, figsize=(10, 13), layout="constrained"); P = [("1", 0, 75, ORANGE), ("2", 46.25, 61, BLUE), ("3", 75, 122, ORANGE), ("4", 122, 141.5, ORANGE), ("5", 141.5, 142.7, DIM)]
for r, a in enumerate(ax):
    t = 30 * r; spec(a, t, t + 30, 1500, 2048, 1024, -62, -20); a.set_ylim(0, 2500); a.set_yticks([500, 1500], ["500", "1,500 Hz" if r == 0 else "1,500"]); a.set_xticks(range(t, t + 30, 5), [S(q) for q in range(t, t + 30, 5)])
    for k in range(75):
        c = 2.10 + k * 1.911
        if t <= c < t + 30 and c < 141.4: a.plot([c, c], [1530, 1620], color=INK, lw=3)
    for n, u, v, c in P:
        u, v = max(u, t), min(v, t + 30)
        if v > u: y = 1720 if n != "2" else 2060; a.plot([u, v], [y, y], color=c, lw=5, solid_capstyle="butt"); a.text(u + (1.3 if n == "1" and t == 60 else .1), y + 25, n, color=c, fontsize=27, va="bottom")
fig.savefig(OUT + "map.png", dpi=100); plt.close(fig)
fig, a = plt.subplots(figsize=(10, 8.6), layout="constrained"); spec(a, 49.4, 52.8, 5600, 2048, 256, -88, -30); a.set_yticks([215, 2188, 2618, 4585, 5016], ["215 Hz", "2,188", "2,618", "4,585", "5,016"]); a.set_xticks([50, 51, 52], ["0:50", "0:51", "0:52"])
for f in (2000, 3170, 5070): a.plot([49.4, 49.62], [f, f], color=ORANGE, lw=5); a.plot([52.58, 52.8], [f, f], color=ORANGE, lw=5); a.text(52.55, f, f"{f:,}", color=ORANGE, ha="right", va="center", bbox=dict(fc=BG, ec="none", pad=3))
fig.savefig(OUT + "lines.png", dpi=100); plt.close(fig)
for n, k in (("map", 128), ("lines", 128)):
    im = Image.open(OUT + n + ".png").convert("RGB"); big = Image.new("RGB", (im.width, im.height + 200), ORANGE); big.paste(im, (0, 0)); im.quantize(palette=big.quantize(k), dither=Image.Dither.NONE).save(OUT + n + ".png", optimize=True)
f = glob.glob(O + "WINGSET-*")[0]
for n, t, q in (("start", 0, 10), ("end", 124, 10)): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t), "-t", str(q), "-i", f, "-map", "0:a", "-af", f"volume=.4,afade=t=out:st={q - .1}:d=0.1", "-b:a", "96k", "-map_metadata", "-1", OUT + n + ".mp3"], check=True)
