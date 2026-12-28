"""Pictures and sounds for the wiki page ZUFCHO. From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/zufcho-page/draw.py   (numpy, scipy, matplotlib; ffmpeg)
channels.png: both channels as spectrograms. e.png: the wave of the E in four videos. left.mp3, right.mp3, e-pair.mp3: made quieter, otherwise unchanged."""
import csv, collections, os, sys, glob, subprocess, numpy as np
sys.argv = ["", "/nowhere"]; src = open("analysis/zufcho-page/measure.py").read().split("Zf = g(")[0]; exec(src)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; OUT = "analysis/zufcho-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
X = dec(g(O + "ZUFCHO*"))
def spec(a, x, top=3700, n=1764, h=220):
    q = np.pad(x, n // 2); G = np.abs(np.array([np.fft.rfft(q[i:i + n] * np.hanning(n), 4096) for i in range(0, len(x), h)])).T; f = np.arange(G.shape[0]) * R / 4096; k = f <= top * 1.02; d = 20 * np.log10(G[k] + 1e-6); v = np.percentile(d, 99.5)
    a.pcolormesh(np.arange(G.shape[1]) * h / R, f[k], d, cmap=CM, vmin=v - 45, vmax=v, shading="nearest", rasterized=True); a.set_ylim(0, top); a.set_xlim(0, 3.82); a.tick_params(length=0); a.set_yticks([0, 1000, 2000, 3000], ["0", "1,000", "2,000", "3,000 Hz"])
fig, ax = plt.subplots(2, 1, figsize=(10, 9.6), layout="constrained", sharex=True)
for a, c, t in zip(ax, (0, 1), ("Left: a voice over a low rumble", "Right: the letter E, then the handshake")): spec(a, X[:, c]); a.set_title(t, loc="left", fontsize=28, color=INK)
def bar(a, x0, x1, t, y=3530): a.plot([x0, x1], [y, y], color=ORANGE, lw=5, solid_capstyle="butt"); a.text((x0 + x1) / 2, y - 90, t, ha="center", va="top", color=INK, fontsize=25, bbox=dict(fc=BG, ec="none", alpha=.75, pad=4))
bar(ax[0], .44, 2.62, "the phrase"); bar(ax[1], 1.12, 1.66, "E"); bar(ax[1], 2.81, 3.80, "handshake"); ax[1].text(2.3, 1500, "silence", ha="center", color=DIM); ax[1].set_xticks([0, 1, 2, 3], ["0 s", "1 s", "2 s", "3 s"])
fig.savefig(OUT + "channels.png", dpi=100); plt.close()
V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8")))
def example(ser, c):
    n = collections.Counter(v["audio_md5"] for v in V if v["series"] == ser and v["char"] == c); m = n.most_common(1)[0][0]; return F1 + ("original/" if ser == "unnamed" else "brill/") + os.path.basename(next(v for v in V if v["audio_md5"] == m)["path"])
z = X[:, 1]; j = int(1.144 * R); n = int(.42 * R); p = z[j:j + n]; B = bp(z)[j:j + n]; rows = [("ZUFCHO", B)]; raw = {}
for lab, f in (("Original series, 2015", example("unnamed", "E")), ("BRILL, February 2016", example("brill", "E")), ("EL, on Twitter", T + "EL series/♐EL 1274.mp4")):
    x = dec(f)[:, 0]; b = bp(x); q, i = best(b, B); rows.append((lab, b[i:i + n])); raw[lab] = x[i:i + n]
fig, ax = plt.subplots(4, 1, figsize=(10, 9), layout="constrained", sharex=True)
for a, (lab, w) in zip(ax, rows): a.plot(np.arange(2205) / R * 1000, w[4410:6615] / abs(w).max(), color=ORANGE if lab == "ZUFCHO" else BLUE, lw=3); a.set_title(lab, loc="left", fontsize=26); a.set_yticks([]); a.set_xlim(0, 50); a.set_ylim(-1.05, 1.05); a.tick_params(length=0)
ax[3].set_xticks([0, 10, 20, 30, 40, 50], ["0", "10", "20", "30", "40 ms", ""]); fig.savefig(OUT + "e.png", dpi=100); plt.close()
import scipy.io.wavfile as wf
def mp3(x, name): wf.write(OUT + "t.wav", R, x.astype(np.float32)); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", OUT + "t.wav", "-c:a", "libmp3lame", "-b:a", "128k", "-map_metadata", "-1", OUT + name], check=True); os.remove(OUT + "t.wav"); print(name, round(len(x) / R, 2), "s, largest value", round(abs(x).max(), 2))
pad = np.zeros(R // 5); mp3(np.r_[pad, X[:, 0] * .25, pad], "left.mp3"); mp3(np.r_[pad, z * .25, pad], "right.mp3")
o = raw["Original series, 2015"]; e = z[j:j + n]; mp3(np.r_[pad, e * .5, np.zeros(R // 2), o * .5 * e.std() / o.std(), pad], "e-pair.mp3")
