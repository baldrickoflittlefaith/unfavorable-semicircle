"""Three older drawings again, dark and with letters that can be read on a phone. The data and the calculations are those of the scripts named in each part.
From the project folder:  HE=EMPTYFOLDER HM=HARVESTMAP python analysis/harvest-sound-page/figures_large.py HARVESTBYTES > analysis/harvest-sound-page/figures_large.txt
HARVESTMAP, HARVESTBYTES: the WORK folders of analysis/harvest-map/run.sh and analysis/harvest-bytes/run.sh"""
import sys, os, json, subprocess, numpy as np; B = os.path.realpath(sys.argv[1]); TOP = os.getcwd(); sys.path[:0] = ["analysis/shorter-pages", "analysis/harvest-elsewhere", "analysis/harvest-bytes"]
from kit import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; O = TOP + "/analysis/harvest-sound-page/"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": DIM, "xtick.color": DIM, "ytick.color": DIM, "axes.edgecolor": "#444444", "font.size": 25, "font.family": "Noto Sans"})
def bare(a): a.spines[["top", "right"]].set_visible(False); a.tick_params(length=0)
# 1. where each 8 seconds of the long recording is found (analysis/harvest-elsewhere/figure.py)
from redloc import dec, even, X, R; from lib import rfft, irfft, next_fast_len, resample
f, ax = plt.subplots(1, 2, figsize=(14.3, 8.4), sharey=True); L = 8 * R
for a, nm, s, q, c in ((ax[0], "REDLOC", dec("one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"), 2.0503, BLUE), (ax[1], "DELOCK", dec("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"), 3.1236, ORANGE)):
    y = even(resample(np.pad(s, (0, 8820)), int((len(s) + 8820) * q * R / 8820))); m = next_fast_len(len(y) + L); Y = rfft(y, m); e = np.cumsum(np.r_[0., y ** 2]); e = np.sqrt(e[L:] - e[:-L]); e = np.maximum(e, .2 * np.median(e)); P = []
    for i in range(3 * R, len(X) - L, L): k = int(np.abs(irfft(Y * rfft(X[i:i + L] / np.linalg.norm(X[i:i + L]), m).conj(), m)[:len(e)] / e).argmax()); P.append((i / R, k / R / q))
    P = np.array(P); u = P[:, 1] * q - P[:, 0]; g = max((np.abs(u - v) < .15).sum() for v in u); print(nm, "%d of %d pieces of 8 s on one line" % (g, len(P))); a.plot(*P.T, "o", ms=10, color=c); a.set_title("%s:\n%d of %d in line" % (nm, g, len(P)), loc="left", fontsize=30); a.set_xlabel("Seconds into the recording"); bare(a)
ax[0].set_ylabel("Best place, seconds into the video"); f.tight_layout(); f.savefig(O + "line.png", dpi=70); plt.close(f)
# 2. single points and allowed heights of the slowed layer (analysis/harvest-bytes/figure.py)
os.chdir(B); from vox import P5, decode; f, ax = plt.subplots(2, 1, figsize=(14.3, 14.5), gridspec_kw={"hspace": .5})
A = ax[0]; t = 30865; a = t * 5000 - 1; z = (np.array(P5[a:a + 25000], float) - 30) / 7.5; F = z[2:2 + 24992].reshape(-1, 8); m = (F[:, [0, 1, 3, 4, 5, 7]] < -1800).all(1) & (abs(F[:, [2, 6]] - 862) < 200).all(1); k = next(i for i in range(1, 3000) if m[i:i + 3].all()); s = 2 + 8 * k; x = np.arange(17)
y = (z[s:s + 17] + 2048) / 40.96; g = (decode(np.tile([15, 15, 7, 15], 30))[80:97] + 2048) / 40.96; print("tops %.1f to %.1f%%" % (y[y > 40].min(), y[y > 40].max()))
A.plot(x, g, color=ORANGE, lw=13, alpha=.7, label="predicted by VOX"); A.plot(x, y, color=BLUE, lw=4, marker="o", ms=12, label="measured"); A.axhline(93.7, color=DIM, ls=(0, (4, 4)), lw=3); A.text(16, 96, "IMA would reach here", ha="right", color=DIM); A.set_ylim(-6, 135); A.set_yticks([0, 71, 93.7], ["0%", "71%", "94%"]); A.set_xlabel("Points of the wave, 5,000 a second"); A.set_xticks(range(0, 17, 4)); A.set_title("1. The number 32,767, over and over", loc="left", fontsize=30); A.legend(frameon=False, loc="upper right", ncol=2)
A = ax[1]; h = np.load("levels.npz")["second_recording"]; n, e = np.histogram(h, np.arange(6, 101, .5)); m = n[4:].max(); A.fill_between((e[1:] + e[:-1]) / 2, np.minimum(n, m * 1.05), color=BLUE, lw=0, step="mid")
for i in range(1, 8): A.plot([1552 * (2 * i + 1) / 8 / 40.96] * 2, [m * 1.12, m * 1.32], color=ORANGE, lw=6); A.plot([12.5 * (i + .5)] * 2, [m * 1.42, m * 1.62], color=DIM, lw=6)
A.text(76, m * 1.16, "VOX predicts", color=ORANGE); A.text(100, m * 1.7, "IMA predicts", color=DIM, ha="right"); A.set_ylim(0, m * 1.9); A.set_xlim(6, 100); A.set_yticks([]); A.set_xlabel("Height of the point after a 32,767, % of the full range"); A.set_title("2. How often each height occurs", loc="left", fontsize=30)
for A in ax: bare(A)
f.savefig(O + "format.png", dpi=70, bbox_inches="tight", pad_inches=.2); plt.close(f); os.chdir(TOP)
# 3. the last 58 seconds of the first tone recording (analysis/harvest-map/make.py; tones from main.json)
from scipy.signal import spectrogram; r = 4410; w = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "analysis/harvest-map/harvest-tone-recording-first-averaged.mp3", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float); T = json.load(open("analysis/harvest-map/main.json"))["early"]
f, ax = plt.subplots(2, 1, figsize=(14.3, 13)); q, s, P = spectrogram(w, r, nperseg=1024, noverlap=1024 - 128, nfft=4096); q0 = (q > 30) & (q < 520); P = 10 * np.log10(P[q0] + 1e-14); P -= np.median(P)
for A, a in zip(ax, (117, 146)):
    A.imshow(P[::-1], extent=(s[0], s[-1], 30, 520), aspect="auto", cmap="gray", vmin=0, vmax=24, interpolation="bilinear"); A.set_xlim(a, a + 29); A.set_ylim(30, 540); A.set_ylabel("Hz"); bare(A)
    for t in T:
        u = max(t["a"], a); v = min(t["b"], a + 29)
        if v - u > .4: A.plot([u, v], [t["f"] + 22] * 2, color=ORANGE, lw=5); A.text(u, t["f"] + 30, "%.0f" % t["f"], color=ORANGE, va="bottom", weight="bold")
ax[1].set_xlabel("Seconds into the first tone recording"); f.tight_layout(); f.savefig(O + "tones.png", dpi=70)
