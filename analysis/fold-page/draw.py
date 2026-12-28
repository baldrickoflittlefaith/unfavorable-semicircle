"""Pictures for the wiki page FOLD. From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/fold-page/draw.py   (numpy, scipy, matplotlib, Pillow, ffmpeg)
frames.png: the shade of every frame, a second to a row. sound.png: the whole sound, wave and spectrogram. pulses.png: the 16 pulses."""
import sys, numpy as np
sys.path[:0] = ["analysis/fold-page", "analysis/shorter-pages"]; from measure import dec; from sound import x, R, peaks; from kit import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
OUT = "analysis/fold-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
s = np.median(dec("rgb24", 3), 1); im, d = sheet(37 * 29 + 24); X, Y = 118, 12
put(im, s.reshape(37, 30, 3), X, Y, 870, 37 * 29); d.rectangle([X - 5, Y - 5, X + 58 + 4, Y + 29 + 4], outline=ORANGE, width=5)
for t in range(0, 37, 6): words(d, 100, Y + 29 * t + 27, "0:%02d" % t, n=36, a="rs")
im.save(OUT + "frames.png", optimize=True)
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
def wave(a, t0, t1, px, c=BLUE): h = int((t1 - t0) * R / px); y = x[int(t0 * R):int(t0 * R) + h * px]; y = np.pad(y, (0, h * px - len(y))).reshape(px, h); a.fill_between(np.linspace(t0, t1, px), y.min(1), y.max(1) + .01, color=c, lw=.6); a.set_xlim(t0, t1); a.set_ylim(-1.05, 1.3); a.tick_params(length=0)
fig, ax = plt.subplots(2, 1, figsize=(10, 9), layout="constrained", height_ratios=[1, 1.25]); T = [(0, .43), (.43, 4.69), (4.69, 21.22), (21.22, 24.04), (24.04, 36.73), (36.73, 36.84)]
wave(ax[0], 0, 37, 850); ax[0].set_yticks([-1, 0, 1], ["−1", "0", "1"]); ax[0].axhline(0, color=DIM, lw=1.5); ax[0].set_ylim(-1.05, 1.62); ax[0].set_xticks([])
for i, (a, b) in enumerate(T): ax[0].text({0: -.7, 5: 37.6}.get(i, (a + b) / 2), 1.22, str(i + 1), color=ORANGE, ha="center", va="bottom", fontsize=28)
n, h = 2048, 1024; y = np.pad(x, n // 2); G = np.array([np.abs(np.fft.rfft((y[i:i + n] - y[i:i + n].mean()) * np.hanning(n)))[:190] for i in range(0, len(y) - n, h)]).T * 4 / n
ax[1].imshow(20 * np.log10(G + 1e-7), origin="lower", aspect="auto", cmap=CM, vmin=-72, vmax=-18, extent=(0, G.shape[1] * h / R, 0, 190 * R / n), interpolation="antialiased"); ax[1].set_xlim(0, 37); ax[1].set_ylim(0, 4000); ax[1].tick_params(length=0)
ax[1].set_yticks([1000, 2000, 3000], ["1,000 Hz", "2,000", "3,000"]); ax[1].set_xticks(range(0, 37, 6), ["0:%02d" % t for t in range(0, 37, 6)])
for a in ax: [a.axvline(b, color=ORANGE, lw=2) for _, b in T[:5]]
fig.savefig(OUT + "sound.png", dpi=100); plt.close(fig)
p = peaks(4.5, 21.3, 0); g = np.r_[1.111, np.diff(p)]; fig, ax = plt.subplots(2, 1, figsize=(10, 6.6), layout="constrained")
for a, t0 in zip(ax, (4.6, 13.05)):
    wave(a, t0, t0 + 8.5, 950); a.set_ylim(-1.05, 1.4); a.set_yticks([]); r = range(int(t0) + 1, int(t0 + 8.5) + 1, 2); a.set_xticks(r, ["0:%02d" % t for t in r])
    for i, t in enumerate(p):
        if t0 < t < t0 + 8.5: e = g[i] < 1.05; a.text(t, .95, str(i + 1), color=ORANGE if e else INK, ha="center", va="bottom", fontsize=30, fontweight="bold" if e else None)
fig.savefig(OUT + "pulses.png", dpi=100)
for n in ("sound", "pulses"):   # fewer colours, smaller files; the orange is given a share of the palette
    m = Image.open(OUT + n + ".png").convert("RGB"); big = Image.new("RGB", (m.width, m.height + 200), ORANGE); big.paste(m, (0, 0)); m.quantize(palette=big.quantize(128), dither=Image.Dither.NONE).save(OUT + n + ".png", optimize=True)
