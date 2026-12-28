"""Pictures and sounds for the wiki page "The unknown voice". Run from the project folder, after measure.py:
  OMP_NUM_THREADS=1 nice python3 -B analysis/voice-page/draw.py
Makes cuts.png, gap.png, full-reading.mp3 and freebird3.mp3 beside this file. The sounds are only converted to MP3: not cleaned, joined or made louder."""
import sys, glob, subprocess, numpy as np
sys.path.insert(0, "analysis/voice-page"); from measure import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.signal import spectrogram
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; OUT = "analysis/voice-page/"
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 20, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
x = dec(FULL); K = clips(); a7, a8 = (dec(K[c, "brill"][1]) for c in "78"); p7, p8 = place(a7, x), place(a8, x); t = np.arange(len(x)) / R
fig, (a, b) = plt.subplots(2, 1, figsize=(10, 10.4), height_ratios=[1, 1.15], layout="constrained")
w = (t > 57.4) & (t < 62.8); a.plot(t[w], x[w] / abs(x[w]).max(), color=DIM, lw=.8); a.set_xlim(57.4, 62.8); a.set_ylim(-1.1, 2.6); a.set_yticks([])
for c in "789": a.text(segs[c]["start"] + segs[c]["length"] / 2, -1.02, c, ha="center", va="bottom", fontsize=26)
for p, y, col, c in ((p7, 1.4, BLUE, "7"), (p8, 2.0, ORANGE, "8")):
    a.plot([p[0], p[1]], [y, y], color=col, lw=7, solid_capstyle="butt"); a.text(p[0] + .02, y + .12, f"The clip that says {c}", va="bottom")
a.axvspan(p8[0], p7[1], color=INK, alpha=.16, lw=0); a.set_xticks(range(58, 63), [f"{i} s" for i in range(58, 63)]); a.set_title("Part of the full recording, and where two clips lie in it", loc="left", fontsize=22)
i, j = int((p8[0] + .02) * R), int((p7[1] - .02) * R); top = abs(x[i:j]).max()
for y, u, col, lab in ((3, x[i:j], DIM, "The full recording"), (1.5, a7[i - p7[4]:j - p7[4]], BLUE, "The end of the 7 clip"), (0, a8[i - p8[4]:j - p8[4]], ORANGE, "The start of the 8 clip")):
    b.plot(t[i:j], u / abs(u).max() * .5 + y, color=col, lw=1.6); b.text(t[i], y + .57, lab, va="bottom")
b.set_yticks([]); b.set_ylim(-.7, 4.1); b.set_xlim(t[i], t[j]); b.xaxis.set_major_locator(plt.MultipleLocator(.05)); b.xaxis.set_major_formatter(lambda v, _: f"{v:.2f} s"); b.set_title("The shaded part, much enlarged: the same faint noise in all three", loc="left", fontsize=22)
for q in (a, b): q.tick_params(length=0)
fig.savefig(OUT + "cuts.png", dpi=100); plt.close()
y = dec(FULL, 44100)[:int(11.2 * 44100)]; f, s, Z = spectrogram(y, 44100, nperseg=2048, noverlap=1536); k = f < 14000
fig, a = plt.subplots(figsize=(10, 6.6), layout="constrained")
a.pcolormesh(s, f[k] / 1000, 10 * np.log10(Z[k] + 1e-14), cmap=LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"]), vmin=-112, vmax=-45, shading="nearest", rasterized=True)
a.set_yticks([0, 1.7, 4.8, 8, 12], ["0", "1,700 Hz", "4,800 Hz", "8,000 Hz", "12,000 Hz"]); a.set_xticks([segs[c]["start"] + segs[c]["length"] / 2 for c in "ABCDEF"], list("ABCDEF"), fontsize=26); a.tick_params(length=0)
fig.savefig(OUT + "gap.png", dpi=100); plt.close()
mp3 = lambda src, out, *o: subprocess.run(["ffmpeg", "-v", "error", "-y", *o, "-i", src, "-map", "0:a:0", "-map_metadata", "-1", "-ac", "1", "-ar", "44100", "-b:a", "56k", OUT + out], check=True)
mp3(FULL, "full-reading.mp3"); mp3(glob.glob("one-offs/second-channel/*MAX_TEND*")[0], "freebird3.mp3", "-t", "21.5")
