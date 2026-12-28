"""Sound clips and pictures of the music under RUN's noise (CHECKS.txt, 5).
   OMP_NUM_THREADS=1 nice PYTHON -B analysis/run-song/clips.py RUN.mp4 > analysis/run-song/clips.txt      (project folder; numpy, scipy, matplotlib, ffmpeg)"""
import sys, os, json, subprocess; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.signal import stft, istft, resample_poly
from scipy.ndimage import median_filter, uniform_filter1d
from loop import load, r
import chords4 as A
x = load(sys.argv[1]); mid = resample_poly(x, 1, 10, axis=0).mean(1); hz = A.hz; G = json.load(open(HERE + "/chords4.json")); p = G["length"]; st = [g[0] for g in G["chords"] if g[0] > 47]
FORM = ["Gb", "Ab", "Gb", "Fm"] + ["Db", "Ebm"] * 4 + ["Gb", "Ab", "Gb", "Fm"] * 3
def save(y, name, title, sr=r):
    y = y / np.abs(y).max() * .6; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-metadata", "title=" + title, "-metadata", "artist=project's own processing", "-ar", "22050", "-b:a", "80k", HERE + "/" + name], input=y.astype("<f4").tobytes(), check=True)
# cleaning: keep, at each moment, only pitches that stand out from their neighbours for about a second. Nothing about keys or chords goes in.
N = 2205; f, t, Z = stft(mid, r, nperseg=N, noverlap=N - 245, nfft=2 * N, boundary="zeros"); P = uniform_filter1d(abs(Z) ** 2, 9, axis=1); a, b = np.searchsorted(f, [60, 1100]); fl = np.zeros_like(P)
for k in range(a, b): w = max(5, int(k * .09)); fl[k] = np.median(P[max(0, k - w):k + w + 1], 0)
s = np.where(fl > 0, P / np.maximum(fl, 1e-12), 0); g = np.zeros_like(P); g[a:b] = (np.clip(s[a:b] - 2.5, 0, None) / (np.clip(s[a:b] - 2.5, 0, None) + 6)) ** 1.5
_, y = istft(Z * g, r, nperseg=N, noverlap=N - 245, nfft=2 * N, boundary=True); y = y[:len(mid)]; y = np.pad(y, (0, len(mid) - len(y)))
cut = lambda v, u, e: v[int(u * r):int(e * r)] * np.clip(np.minimum(np.arange(int(e * r) - int(u * r)), int(e * r) - int(u * r) - np.arange(int(e * r) - int(u * r))) / (.3 * r), 0, 1)
save(cut(y, 48.4, 145.3), "cleaned.mp3", "RUN 0:48 to 2:25, cleaned by this project"); save(cut(y, 96.8, 145.3), "cleaned-end.mp3", "RUN 1:37 to 2:25, cleaned by this project"); save(cut(mid, 96.8, 113), "before.mp3", "RUN 1:37 to 1:53, both sides added")
# what the cleaning did: strength on the seven names of the key against the five others, 80 to 500 Hz
def ratio(v, u, e):
    q = v[int(u * r):int(e * r)]; Q = np.abs(np.fft.rfft(q * np.hanning(len(q)))) ** 2; F = np.fft.rfftfreq(len(q), 1 / r); i = (F > 80) & (F < 320); m = 69 + 12 * np.log2(F[i] / 440); n = np.round(m).astype(int) % 12; k = np.isin(n, [0, 1, 3, 5, 6, 8, 10]); return 10 * np.log10((Q[i][k].sum() / 7) / (Q[i][~k].sum() / 5))
print("Strength per semitone in the key (C C# D# F F# G# A#) against the other five, 80 to 320 Hz, dB: before, after"); [print(f"   {u} to {e} s: {ratio(mid, u, e):.1f}, {ratio(y, u, e):.1f}") for u, e in ((10, 24), (25, 36), (48.7, 97), (97, 145))]
print("Level of the whole sound taken away, 0:48 to 2:25: %.1f dB" % (10 * np.log10((cut(mid, 49, 145) ** 2).mean() / (cut(y, 49, 145) ** 2).mean())))
# our own tones: the notes measured in confirm.txt that belong to the chord and stand 15 dB or more out, F#2 to A#4
NOTE = {"Gb1": "F#2 A#2 C#3 F3 F#3 A#3 C#4 F4", "Ab": "G#2 C3 D#3 F#3 G#3 C4 D#4 F#4", "Gb3": "F#2 A#2 C#3 F3 F#3 A#3 C#4 F4", "Fm": "F2 G#2 C3 D#3 F3 G#3 C4 D#4", "Db": "C#2 F2 G#2 C3 C#3 F3 G#3 C4 C#4 F4", "Ebm": "D#2 F#2 A#2 C#3 D#3 F#3 A#3 C#4 D#4"}
mi = lambda s: "C C# D D# E F F# G G# A A# B".split().index(s[:-1]) + 12 * int(s[-1]) + 12; T = np.arange(int(145.4 * r)) / r; o = np.zeros(len(T))
for a0, c in zip(st, FORM):
    for q in NOTE.get(c, NOTE["Gb1"]).split(): e = np.clip(np.minimum((T - a0) / .08, (a0 + p - T) / .15), 0, 1); o += e * np.sin(2 * np.pi * hz(mi(q)) * T) * (200 / hz(mi(q))) ** .4 / 8
LINE = [(100.5, 66 - .8), (103.5, 68), (104.9, 66), (109.0, 65), (111.5, 68), (112.2, 66), (116.0, 65), (117.5, 68), (119.4, 66), (122.7, 65), (125.8, 68), (127.0, 66), (130.4, 65), (133.6, 68), (134.6, 66), (137.6, 65), (141.2, 68), (142.1, 66), (145.3, 66)]; LINE[0] = (100.5, 65)
l = np.zeros(len(T))
for (u, m), (e, _) in zip(LINE[:-1], LINE[1:]): l += np.clip(np.minimum((T - u) / .06, (e - T) / .06), 0, 1) * np.sin(2 * np.pi * hz(m) * T)
save(cut(o + .55 * l, 48.4, 145.3), "chords-ours.mp3", "Chords and line measured in RUN, played as plain tones by this project")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM = "#0c0c0c", "#f2f2f0", "#a9a9a4"; cm = LinearSegmentedColormap.from_list("b", [BG, "#12325c", "#2a78d6", "#a9cdf6", "#ffffff"]); plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.edgecolor": "#3a3a38", "xtick.color": DIM, "ytick.color": DIM, "axes.labelcolor": DIM, "font.size": 21, "font.family": "DejaVu Sans"})
n = 6615; f, t, Z = stft(mid, r, nperseg=n, noverlap=n - 441, nfft=17640); D = 20 * np.log10(abs(Z) + 1e-7); clock = lambda v, _=None: f"{int(v) // 60}:{int(v) % 60:02d}"; nice = {"Gb": "G♭maj7", "Ab": "A♭7", "Fm": "Fm7", "Db": "D♭maj7", "Ebm": "E♭m7"}
def show(ax, u, e, lo, hi, labels, every, rot=0):
    i = (f > lo * .98) & (f < hi * 1.02); j = (t > u) & (t < e); d = D[i][:, j]; d = d - np.median(d, 0); ax.pcolormesh(t[j], 69 + 12 * np.log2(f[i] / 440), d, vmin=2, vmax=26, cmap=cm, rasterized=True, shading="nearest"); ax.set_xlim(u, e); ax.set_ylim(69 + 12 * np.log2(lo / 440), 69 + 12 * np.log2(hi / 440)); ax.set_yticks([mi(q) for q in labels]); ax.set_yticklabels([q.replace("F#", "G♭").replace("G#", "A♭").replace("C#", "D♭").replace("D#", "E♭").replace("A#", "B♭") for q in labels]); ax.set_xticks(np.arange(np.ceil(u / every) * every, e, every)); ax.xaxis.set_major_formatter(clock)
    for a0, c in zip(st, FORM):
        if u - .5 < a0 < e - 1:
            ax.axvline(a0, color="#6b6b68", lw=1.2, ls=(0, (3, 3))); ax.annotate(nice[c], (a0 + p / 2, 1.02), xycoords=("data", "axes fraction"), ha="center", va="bottom", fontsize=16, rotation=rot, color=INK)
fig, ax = plt.subplots(4, 1, figsize=(10, 21), gridspec_kw=dict(hspace=.33)); L = ["F#2", "A#2", "C#3", "F3", "G#3", "C4", "D#4"]
for q in range(4): u = st[0] + 6 * p * q; show(ax[q], u, u + 6 * p, 88, 330, L, 5)
ax[0].set_title("The chords under RUN's noise, 0:48 to 2:25", fontsize=24, pad=50, color=INK, loc="left"); fig.savefig(HERE + "/chords-map.png", dpi=100, bbox_inches="tight", pad_inches=.25); plt.close(fig)
n = 1764; f, t, Z = stft(mid, r, nperseg=n, noverlap=n - 220, nfft=17640); D = 20 * np.log10(abs(Z) + 1e-7); fig, ax = plt.subplots(2, 1, figsize=(10, 11), gridspec_kw=dict(hspace=.35))
for q, (u, e) in enumerate(((97, 121.2), (121.2, 145.4))):
    show(ax[q], u, e, 270, 480, ["D#4", "F4", "F#4", "G#4", "A#4"], 5)
    for v in (104.0, 111.9, 119.0, 126.6, 134.2, 141.7):
        if u < v < e: ax[q].plot([v], [69.25], marker="v", ms=15, color="#eda100", mec=BG, mew=2)
ax[0].set_title("The line above the chords; orange: its high note", fontsize=22, pad=48, color=INK, loc="left"); fig.savefig(HERE + "/line.png", dpi=100, bbox_inches="tight", pad_inches=.25); plt.close(fig)
R = {}
for ln in open(HERE + "/loop.txt"):
    if ln.startswith("    10.8 to") and "(" in ln: R[0] = [float(v.split("(")[0]) for v in ln.split(":")[1].split()]
    if ln.startswith("    48.5 to") and "(" in ln: R[1] = [float(v.split("(")[0]) for v in ln.split(":")[1].split()]
fig, ax = plt.subplots(figsize=(10, 6.5)); k = [1, 2, 3, 4, 8, 16]
for v, c, lab, y0 in ((R[0], "#3987e5", "0:11 to 0:24: one loop", .89), (R[1], "#d95926", "0:48 to 1:35: an echo that wears away", .27)):
    ok = ~np.isnan(v); ax.plot(np.array(k)[ok], np.array(v)[ok], "-o", color=c, lw=3, ms=11, mec=BG, mew=2); ax.text(2.6, y0, lab, color=INK, fontsize=21)
ax.set_ylim(-.03, 1); ax.set_xlim(.5, 16.5); ax.set_xticks(k); ax.set_yticks([0, .5, 1]); ax.grid(axis="y", color="#2c2c2a"); ax.set_xlabel("periods of 0.753 s between two copies"); ax.set_title("Likeness of two copies of the noise (1 = identical)", fontsize=22, loc="left", color=INK, pad=18); [ax.spines[s].set_visible(False) for s in ("top", "right", "left")]; fig.savefig(HERE + "/echo.png", dpi=100, bbox_inches="tight", pad_inches=.25)
