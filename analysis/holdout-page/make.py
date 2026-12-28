"""make.py VIDEO TEXT [BYTES.npz KEY.npy] : the pictures and the short sounds of the page. VIDEO = HOLDOUT.webm, TEXT = second argument of read_holdout.py.
BYTES.npz and KEY.npy come from analysis/holdout-file/run.sh; without them s_points.tsv, saved from them, is used. Needs numpy, scipy, matplotlib, ffmpeg."""
import os, subprocess, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
O = "analysis/holdout-page/"; R = 44100; L = 44106.129; T = open(sys.argv[2]).read()
x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4")
piece = lambda k: x[round(k * L):round((k + 1) * L)]
def mp3(name, y): subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", "80k", "-map_metadata", "-1", O + name], input=(y * .3).astype("<f4").tobytes(), check=True); print(name, len(y) / R, "s", os.path.getsize(O + name) // 1000, "kB")
gap = np.zeros(R // 2); mp3("first-30-seconds.mp3", x[:round(30 * L)])
e = [k for k, c in enumerate(T) if c == "e"]; print("pieces used (from 1): e", e[0] + 1, "and", e[-1] + 1, "; t", T.index("t") + 1, "; space", T.index(" ") + 1)
mp3("space-t-e.mp3", np.r_[piece(T.index(" ")), gap, piece(T.index("t")), gap, piece(e[0])]); mp3("e-twice.mp3", np.r_[piece(e[0]), gap, piece(e[-1])])
BG, FG, OR, BL = "#0c0c0c", "#f3f3f1", "#ff8a3d", "#5aa9ff"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#555555", "font.size": 25, "font.family": "Noto Sans"})
fig, ax = plt.subplots(3, 1, figsize=(10, 12.8))
for r in range(3):
    f, t, S = spectrogram(x[round(10 * r * L):round((10 * r + 10) * L)], R, nperseg=1024, noverlap=768); m = f < 5000
    ax[r].pcolormesh(t, f[m] / 1000, 10 * np.log10(S[m] + 1e-12), vmin=-75, vmax=-30, cmap="inferno", rasterized=True); ax[r].set_xlim(0, 10 * L / R); ax[r].set_xticks([0, 5, 10], [str(10 * r + k) for k in (0, 5, 10)]); ax[r].set_yticks([0, 2, 4])
    for i in range(10): c = T[10 * r + i]; ax[r].axvline(i * L / R, color="#ffffff", lw=1); ax[r].text((i + .5) * L / R, 5.1, c if c != " " else "space", ha="center", va="bottom", fontsize=38 if c != " " else 19, color=OR if c != " " else "#a5a5a2")
ax[1].set_ylabel("thousands of hertz"); ax[2].set_xlabel("seconds"); fig.subplots_adjust(left=.1, right=.97, top=.94, bottom=.1, hspace=.42); plt.savefig(O + "first-30-seconds.png", dpi=100); plt.close()
fig, ax = plt.subplots(3, 1, figsize=(10, 9.6), sharex=True, sharey=True)
for a, k, c in zip(ax, (e[0], e[-1], T.index("t")), "eet"): y = piece(k)[4000:4000 + 353]; a.plot(np.arange(len(y)) / 44.1, y, color=OR if c == "e" else BL, lw=3); a.set_title("%s, second %s" % (c, format(k + 1, ",")), loc="left", fontsize=27); a.set_xlim(0, 8); a.set_ylim(-1.45, 1.45); a.set_yticks([-1, 0, 1])
ax[2].set_xlabel("thousandths of a second"); fig.subplots_adjust(left=.1, right=.97, top=.94, bottom=.11, hspace=.38); plt.savefig(O + "same-letter.png", dpi=100); plt.close()
if len(sys.argv) > 4: key = np.load(sys.argv[4], allow_pickle=True).item(); b = np.load(sys.argv[3])["b"][[k for k in key if key[k] == "s"][0]][:4996].reshape(-1, 4); np.savetxt(O + "s_points.tsv", b, "%.1f", "\t", header="the values of the noise of s, averaged over its copies, on a scale of 0 to 255: one row for each four", comments="# ")
b = np.loadtxt(O + "s_points.tsv"); fig, ax = plt.subplots(2, 1, figsize=(10, 9), sharex=True); r = np.arange(len(b)) / 1250
for a, c, col, nm in ((ax[0], 2, OR, "Third value of every four"), (ax[1], 3, BL, "Fourth value of every four")): a.plot(r, b[:, c], ".", ms=8, color=col); a.set_title(nm, loc="left", fontsize=27); a.set_ylim(-12, 267); a.set_yticks([0, 128, 255]); a.set_xlim(0, .5)
ax[1].set_xlabel("seconds"); fig.subplots_adjust(left=.1, right=.96, top=.93, bottom=.12, hspace=.28); plt.savefig(O + "s-values.png", dpi=100)
