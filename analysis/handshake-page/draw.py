"""Pictures and sounds for the wiki page "The handshake". From the project folder, after spans.py:
  OMP_NUM_THREADS=1 nice python3 -B analysis/handshake-page/draw.py
Makes labelled.png, where.png, tones.png, slid.png and three MP3s beside this file. handshake.mp3 and parts.mp3 are ZUFCHO's right side, made quieter. tones-only.mp3 is our rebuilding (analysis/signals/part2/hs_picture.npz)."""
import sys, subprocess, numpy as np
sys.path.insert(0, "analysis/handshake-page"); from spans import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; OUT = "analysis/handshake-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 19, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
def spec(a, x, top, n=2756, rng=42):
    h = 110; q = np.pad(x, n // 2); G = np.array([np.abs(np.fft.rfft(q[i:i + n] * np.hanning(n), 16384)) for i in range(0, len(x), h)]).T; f = np.arange(G.shape[0]) * R / 16384; k = f <= top * 1.02; d = 20 * np.log10(G[k] + 1e-6); a.pcolormesh(np.arange(G.shape[1]) * h / R, f[k], d, cmap=CM, vmin=np.percentile(d, 99.7) - rng, vmax=np.percentile(d, 99.7), shading="nearest", rasterized=True); a.set_ylim(0, top); a.tick_params(length=0)
hs = RAW[int(.1 * R):int(1.09 * R)]
fig, a = plt.subplots(figsize=(10, 7.4), layout="constrained"); spec(a, hs, 1150); a.set_xlim(-.01, 1.02)
a.set_yticks([70, 114, 186, 302, 492, 800, 1100], ["70 Hz", "114 Hz", "186 Hz", "302 Hz", "492 Hz", "800 Hz", "1,100 Hz"]); a.set_xticks([0, .2, .4, .6, .8, 1], ["0 s", "0.2 s", "0.4 s", "0.6 s", "0.8 s", "1 s"])
a.axvline(.412, color=ORANGE, lw=2, ls=(0, (4, 3))); tr = a.get_xaxis_transform(); a.text(.2, 1.02, "first part", transform=tr, ha="center", color=INK, fontsize=21); a.text(.7, 1.02, "second part", transform=tr, ha="center", fontsize=21)
for x0, y0 in ((.70, 700), (.70, 250)): a.add_patch(matplotlib.patches.Ellipse((x0, y0), .17, 330, fill=False, ec=ORANGE, lw=2.5))
a.annotate("the dark gaps above\nand below one tone\nmake the \u201csymbol\u201d", (.62, 690), (.03, 860), color=INK, fontsize=18, va="center", arrowprops=dict(arrowstyle="-", color=ORANGE, lw=2), bbox=dict(fc=BG, ec="none", alpha=.8, pad=4))
fig.savefig(OUT + "labelled.png", dpi=100); plt.close()
z = np.load(OUT + "spans.npz"); T = {n: z[f"a{i}"] for i, n in enumerate(z["names"])}; step, win = float(z["step"]), float(z["win"])
rows = [("ZUFCHO", "ZUFCHO"), ("CAB 267", "CAB and MUL, some clips"), ("LONE, start", "LONE, start"), ("LONE, end", "LONE, 1:14"), ("DEPTH, sound 37, end", "DEPTH, end of sound 37"), ("574016, start", "574016 and DEPTH 36, start"), ("HARVEST, start", "HARVEST, start"), ("HARVEST 0:57:04", "HARVEST, 0:57:04"), ("HARVEST 2:12:37", "HARVEST, 2:12:37"), ("HARVEST 2:55:43", "HARVEST, 2:55:43"), ("HARVEST 6:44:32", "HARVEST, 6:44:32"), ("RAPID, start", "RAPID, start"), ("RAPID 0:51", "RAPID, 0:51"), ("FOLD, start", "FOLD, start"), ("FOLD, end", "FOLD, end"), ("MOTH 0, start", "MOTH, start (slowed)"), ("DUAL 0, start", "DUAL, start"), ("DUAL 0, end", "DUAL, 1:06:00"), ("DDR DONE, start", "DDR DONE, start"), ("RUN, start", "RUN, start")]
fig, a = plt.subplots(figsize=(10, 10.2), layout="constrained")
for i, (k, lab) in enumerate(rows):
    v = T[k]; t = (np.linspace(0, .98 - win, len(v)) + win / 2); a.pcolormesh(t, [i - .3, i + .3], np.array([np.clip(np.nan_to_num(v), 0, 1)] * 2), cmap=CM, vmin=.35, vmax=1, shading="gouraud", rasterized=True)
a.set_yticks(range(len(rows)), [r[1] for r in rows], fontsize=18); a.set_ylim(len(rows) - .4, -.6); a.set_xlim(0, .98); a.axvline(.412, color=ORANGE, lw=2, ls=(0, (4, 3))); a.set_xticks([0, .2, .412, .6, .8], ["0 s", "0.2 s", "0.41 s", "0.6 s", "0.8 s"]); a.tick_params(length=0); a.xaxis.tick_top()
fig.savefig(OUT + "where.png", dpi=100); plt.close()
q = np.load("analysis/signals/part2/hs_picture.npz"); t = np.arange(int(1.02 * R)) / R; m = sum(np.interp(t, q["T"], e) * np.cos(2 * np.pi * f * t + p) for e, f, p in zip(q["A"], q["F"], q["P"])); m = m[int(.03 * R):int(1.02 * R)]
fig, ax = plt.subplots(3, 1, figsize=(10, 13), layout="constrained", sharex=True)
for a, x, s in zip(ax, (hs, np.clip(m, -1, 1), m / abs(m).max()), ("The handshake, as it is in ZUFCHO", "Our ten tones, made too loud, so the peaks are cut off", "The same ten tones with their peaks left alone")): spec(a, x, 1150); a.set_yticks([492, 1000], ["492 Hz", "1,000 Hz"]); a.set_title(s, loc="left", fontsize=21)
ax[2].set_xticks([0, .2, .4, .6, .8], ["0 s", "0.2 s", "0.4 s", "0.6 s", "0.8 s"]); fig.savefig(OUT + "tones.png", dpi=100); plt.close()
d = load(g(A + "Twitter/*DDR*"), 13.36, 2)[:, 0].astype(float); fig, ax = plt.subplots(1, 2, figsize=(10, 6), layout="constrained", sharey=True, width_ratios=[.98, .75])
for a, x, s in zip(ax, (hs, d), ("The handshake", "The end of DDR DONE")): spec(a, x, 1150, 2048); a.set_title(s, loc="left", fontsize=21)
ax[0].set_yticks([492, 1000], ["492 Hz", "1,000 Hz"]); ax[0].set_xticks([0, .5], ["0 s", "0.5 s"]); ax[1].set_xticks([0, .5], ["0 s", "0.5 s"]); fig.savefig(OUT + "slid.png", dpi=100); plt.close()
def mp3(x, n): x = np.r_[np.zeros(R // 5), x, np.zeros(R // 3)]; x = x / abs(x).max() * .5; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", "128k", OUT + n], input=x.astype(np.float32).tobytes(), check=True)
k = int(.412 * R); mp3(hs, "handshake.mp3"); mp3(np.r_[hs[:k], np.zeros(int(.8 * R)), hs[k:]], "parts.mp3"); mp3(m, "tones-only.mp3"); mp3(d[:int(.64 * R)], "ddr-end.mp3")
