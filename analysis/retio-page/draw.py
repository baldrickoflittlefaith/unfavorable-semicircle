"""Pictures and clips for the wiki page RETIO. From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/retio-page/draw.py RECORD [name ...]   (numpy, scipy, matplotlib, Pillow, ffmpeg; joins also numba)
Names: grids sound match falling copies joins clips. Without a name, all. RECORD as in check.py. copies needs copies.tsv: the last panel and the delays of analysis/retio-rest/figure.py, written out as numbers."""
import sys, glob, subprocess, numpy as np
sys.path[:0] = ["analysis/retio-page", "analysis/shorter-pages"]; from check import snd, band, stft, F, R; from kit import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
from scipy.interpolate import PchipInterpolator as curve
OUT = "analysis/retio-page/"; REC = sys.argv[1]; W = sys.argv[2:]; do = lambda n: not W or n in W; D = 3811                                  # the record begins 3,811 samples after RETIO (check.txt)
CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.labelcolor": INK, "axes.edgecolor": BG, "axes.titlesize": 27, "axes.titlelocation": "left"})
C = [(100, -10.48), (110, -8.59), (120, -6.58), (130, -4.47), (140, -2.27), (150, .01), (160, 2.36), (170, 4.76), (180, 7.20), (190, 9.68), (200, 12.18)]          # analysis/retio-rest/straight.txt: semitones fallen, 0 at 150 s
P = curve(*zip(*C), extrapolate=True); NOTE = {"A": 398., "B": 355.}                                                                                          # the two notes at 150 s, Hz
at = lambda f, t: f * 2 ** (-P(t) / 12)
def spec(x, n, hop, a, b, even=0):
    """level in dB by pitch (Hz rows, a to b) and time; even: how much of each row's middle level is taken off"""
    k = np.arange(0, len(x) - n, hop); f = np.arange(n // 2 + 1) * R / n; q = (f >= a) & (f <= b); w = np.hanning(n); S = np.stack([20 * np.log10(np.abs(np.fft.rfft(x[i:i + n] * w))[q] + 1e-3) for i in k]).T; return S - even * np.median(S, 1, keepdims=True), (k + n / 2) / R, f[q]
def show(a, S, t, f, lo=50, hi=99.7): a.imshow(S, origin="lower", aspect="auto", cmap=CM, vmin=np.percentile(S, lo), vmax=np.percentile(S, hi), extent=(t[0], t[-1], f[0], f[-1]), interpolation="antialiased"); a.tick_params(length=0)
def clock(a, ts): a.set_xticks(ts, ["%d:%02d" % divmod(t, 60) for t in ts])
def out(fig, n): fig.savefig(OUT + n, dpi=100); plt.close(fig); m = Image.open(OUT + n).convert("RGB"); big = Image.new("RGB", (m.width, m.height + 200), ORANGE); big.paste(m, (0, 0)); m.quantize(palette=big.quantize(160), dither=Image.Dither.NONE).save(OUT + n, optimize=True)
def save(x, n, t):
    x = x * np.clip(np.minimum(np.arange(len(x)), np.arange(len(x))[::-1]) / (R / 4), 0, 1); x = x * 10 ** (-14 / 20) / np.abs(x).max(); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-metadata", "title=" + t, "-b:a", "128k", OUT + n], input=x.astype("<f4").tobytes(), check=True)
if do("grids"):
    v = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", F, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, 16, 16, 3)
    j = np.abs(np.diff(v.astype(float), axis=0)).mean((1, 2, 3)); e = np.r_[0, np.flatnonzero(j > 25) + 1, len(v)]; im, d = sheet(8 * 172 + 4)
    for i, (a, b) in enumerate(zip(e, e[1:])): x, y = 6 + i % 7 * 142, i // 7 * 172; words(d, x, y + 32, "%d:%02d" % divmod(a // 30, 60), n=34); put(im, v[(a + b) // 2], x, y + 40, 128, 128); d.rectangle([x - 1, y + 39, x + 128, y + 168], outline="#3a3a3a")
    im.save(OUT + "grids.png", optimize=True)
if any(do(n) for n in ("sound", "match", "falling", "clips")): a = snd(F); b = np.r_[np.zeros(D), snd(REC)][:len(a)]; b = np.r_[b, np.zeros(len(a) - len(b))]
if do("sound"):
    fig, ax = plt.subplots(2, 1, figsize=(10, 10.5), layout="constrained", height_ratios=[1, 2.6]); f, t, X = stft(a, R, nperseg=4096, noverlap=3072); _, _, Y = stft(b, R, nperseg=4096, noverlap=3072); q = (f >= 100) & (f <= 700); X, Y = X[q], Y[q]; g = (t // 5).astype(int) % 2; E = np.zeros(X.shape)
    for s in (0, 1): u, w = g == s, g != s; H = (X[:, u] * Y[:, u].conj()).sum(1) / (np.abs(Y[:, u]) ** 2).sum(1); E[:, w] = np.abs(X[:, w] - H[:, None] * Y[:, w]) ** 2
    T = np.arange(0, 200, 10); z = [100 * (1 - E[:, (t >= s) & (t < s + 10)].sum() / (np.abs(X[:, (t >= s) & (t < s + 10)]) ** 2).sum()) for s in T]; print("share by 10 s:", " ".join("%.0f" % v for v in z)); ax[0].bar(T + 5, z, 8.6, color=GREEN); ax[0].set_yticks([0, 20, 40], ["0%", "20%", "40%"]); ax[0].set_xlim(0, 203); ax[0].set_xticks([]); ax[0].tick_params(length=0); ax[0].grid(axis="y", color="#2a2a2a"); ax[0].set_axisbelow(True); ax[0].set_title("Part of the power explained by the record")
    S, t, f = spec(a, 8192, 4410, 0, 900, .5); show(ax[1], S, t, f, 45, 99.8); ax[1].set_xlim(0, 203); ax[1].set_yticks([100, 300, 500, 700], ["100 Hz", "300", "500", "700"]); clock(ax[1], range(0, 201, 40)); ax[1].set_title("Spectrogram")
    box = dict(facecolor="#000000", edgecolor="none", alpha=.8, pad=4); no = lambda s, y, n, c: ax[1].text(s, y, n, color=c, ha="center", va="center", fontsize=32, fontweight="bold", bbox=box); ax[1].plot([2, 201], [860, 860], color=GREEN, lw=5); no(20, 830, "1, 2", GREEN)
    for s, y in ((98, 1), (155, 2)): u = np.arange(s, 202.); ax[1].plot(u, at(NOTE["A"] * y, u) * 1.12, color=ORANGE, lw=3, ls=(0, (3, 3)))
    no(128, 690, "3", ORANGE); no(188, 720, "3", ORANGE); from_mid = lambda s: .23143868 * (s - 149.96) + .03353272 * (s - 149.96) ** 2 / 100 - .01450443 * (s - 149.96) ** 3 / 7500        # the course of the falling notes, carried back to 0 (band.py)
    u = np.arange(3, 122.); ax[1].plot(u, 570 * 2 ** ((from_mid(5) - from_mid(u)) / 12) / 1.32, color="#ffd166", lw=3, ls=(0, (3, 3))); no(48, 290, "4", "#ffd166"); out(fig, "sound.png")
if do("match"):
    fig, ax = plt.subplots(2, 1, figsize=(10, 9), layout="constrained", sharex=True)
    for x, y, n in ((ax[0], a, "RETIO"), (ax[1], b, "The record of 1922")): S, t, f = spec(band(y, 100, 760)[int(27.8 * R):int(38.3 * R)], 4096, 512, 180, 760); show(x, S, t + 27.8, f, 55, 99.8); x.set_title(n); x.set_yticks([200, 400, 600], ["200 Hz", "400", "600"]); x.set_xlim(28, 38); clock(x, range(28, 39, 2))
    out(fig, "match.png")
if do("falling"):
    fig, ax = plt.subplots(2, 1, figsize=(10, 11), layout="constrained"); S, t, f = spec(a[88 * R:], 8192, 2205, 100, 860, .6); t = t + 88; show(ax[0], S, t, f, 45, 99.8); ax[0].set_title("As in the video"); ax[0].set_yticks([200, 400, 600, 800], ["200 Hz", "400", "600", "800"]); ax[0].set_ylim(100, 850)
    g = 250 * 2 ** (np.arange(0, 252) / 96); k = (t >= 98) & (t <= 202); tt = t[k]; Z = np.full((len(g), k.sum()), np.nan)
    for i, (c, s) in enumerate(zip(S[:, k].T, tt)): y = at(g, s); u = (y > 100) & (y < 760); Z[u, i] = np.interp(y[u], f, c)
    m = np.ma.masked_invalid(Z); v = Z[np.isfinite(Z)]; ax[1].imshow(m, origin="lower", aspect="auto", cmap=CM, vmin=np.percentile(v, 45), vmax=np.percentile(v, 99.8), extent=(tt[0], tt[-1], 0, len(g)), interpolation="antialiased"); ax[1].tick_params(length=0); ax[1].set_title("With the fall undone"); r = lambda q: 96 * np.log2(q / 250)
    ax[1].set_yticks([r(q) for q in (355, 398, 720, 820)], ["355 Hz", "398", "720", "820"], color=ORANGE)
    for x in ax: x.set_xlim(88, 202); clock(x, range(100, 201, 20))
    out(fig, "falling.png")
if do("copies"):
    L = [l.rstrip("\n").split("\t") for l in open(OUT + "copies.tsv")]; p = np.array([[float(v) for v in l[1:]] for l in L if l[0] == "pitch"]); q = np.array([[float(v) for v in l[1:]] for l in L if l[0] == "delay"]); fig, ax = plt.subplots(2, 1, figsize=(10, 11), layout="constrained")
    ax[0].plot(p[:, 0], p[:, 2], color=DIM, lw=3); ax[0].plot(p[:, 0], p[:, 1], color=BLUE, lw=3.5); ax[0].set_xscale("log"); ax[0].set_xlim(.3, 2); ax[0].minorticks_off(); ax[0].set_xticks([.4, .5, .8, 1, 2], ["0.4", "0.5", "0.8", "1", "2"]); ax[0].set_ylim(0, 31); ax[0].set_yticks([0, 10, 20]); ax[0].set_title("Likeness of what remains, in spreads"); ax[0].set_xlabel("pitch, the record = 1"); ax[0].text(.8, 21, "lowered copy", color=ORANGE, ha="center"); ax[0].text(1.05, 15.5, "left over from\nthe record itself", color=INK, va="center"); ax[0].text(.31, 27, "with the record of 1922", color=BLUE); ax[0].text(1.95, 27, "with another band", ha="right", color=DIM)
    ax[1].plot([0, 202], [0, 363], color=ORANGE, lw=2, ls=(0, (4, 4))); ax[1].plot(q[:, 0], q[:, 1], "o", ms=13, color=ORANGE); ax[1].plot(q[:, 0], q[:, 2], "o", ms=13, color=GREEN); ax[1].set_xlim(0, 204); ax[1].set_ylim(-60, 420); ax[1].set_yticks([0, 100, 200, 300], ["0", "0.1 s", "0.2", "0.3"]); clock(ax[1], range(0, 201, 40)); ax[1].set_title("Delay behind the record"); ax[1].text(6, 330, "lowered copy", color=ORANGE); ax[1].text(150, 45, "song", color=GREEN)
    for x in ax: x.tick_params(length=0); x.grid(axis="y", color="#2a2a2a"); x.set_axisbelow(True)
    out(fig, "copies.png")
if do("joins"):
    sys.path.insert(0, "analysis/hidden-pieces"); from foldp import curves; from constants import folds
    x = snd(F); v = curves(x, R, 16)["R"].astype("f8"); Q = np.arange(1833, 1873.01, .1); A = folds(v, Q / 16, 4, 48); i = A.argmax(); print("joins: best %.1f samples at %.2f; next, more than 1 away, %.2f" % (Q[i], A[i], A[np.abs(Q - Q[i]) > 1].max()))
    fig, x = plt.subplots(figsize=(10, 5.6), layout="constrained"); x.plot(Q, A, color=BLUE, lw=2.5); x.plot(Q[i], A[i], "o", ms=14, color=ORANGE); x.text(Q[i] + 1.2, A[i], "1,853.0 samples", color=ORANGE, va="center"); x.set_xlim(1833, 1873); x.set_ylim(-.35, .8); x.set_yticks([0, .5], ["0", "0.5"]); x.set_xticks([1840, 1850, 1860, 1870], ["1,840", "1,850", "1,860", "1,870"]); x.set_xlabel("length of piece tried, in samples"); x.set_title("Agreement of the four quarters of the sound"); x.tick_params(length=0); x.grid(axis="y", color="#2a2a2a"); x.set_axisbelow(True); out(fig, "joins.png")
if do("clips"):
    c = lambda x: x[28 * R:48 * R]; save(c(a), "retio-0m28.mp3", "RETIO, 0:28 to 0:48"); save(c(band(b, 100, 700)), "record-same-passage.mp3", "The record of 1922, the same passage, cut to 100 to 700 Hz by this project")
    f, t, X = stft(a[100 * R:134 * R], R, nperseg=4096, noverlap=3584); t = t + 100; M = np.zeros(X.shape)
    for n in NOTE.values():
        for o in (1, 2, 4): M += np.exp(-.5 * (12 * np.log2(np.maximum(f, 1)[:, None] / at(n * o, t)[None]) / .35) ** 2)     # a window a third of a semitone wide on each falling line
    from scipy.signal import istft; y = istft(X * np.minimum(M, 1) * (f < 800)[:, None], R, nperseg=4096, noverlap=3584)[1]; save(y[4 * R:24 * R], "falling-notes.mp3", "RETIO, 1:44 to 2:04, the falling lines only, filtered by this project")
