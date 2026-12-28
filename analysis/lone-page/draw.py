"""Pictures and sounds for the wiki page LONE. From the project folder: OMP_NUM_THREADS=1 nice PYTHON -B analysis/lone-page/draw.py WORK   (numpy, scipy, matplotlib; ffmpeg)
map.png: the whole sound. tones.png, patches.png: parts of it. overload.png: the handshake of ZUFCHO made into LONE's. The mp3 files are made 12 dB quieter, or set to the same loudness as those."""
import sys, subprocess, numpy as np, scipy.io.wavfile as wf
sys.path.insert(0, "analysis/lone-page"); from measure import dec, bp, down, ncc, O, R, TONE
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; OUT = "analysis/lone-page/"; W = sys.argv[1]; CM = LinearSegmentedColormap.from_list("b", [BG, "#0d2c55", "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG, "axes.labelcolor": INK})
x = dec(O + "LONE*")[:, 0]
def spec(a, t0, t1, top, n, h, lo=-62, hi=-18):
    y = x[max(0, int(t0 * R) - n // 2):int(t1 * R) + n // 2]; y = np.r_[np.zeros(max(0, n // 2 - int(t0 * R))), y]; k = range(0, len(y) - n, h); G = np.array([np.abs(np.fft.rfft(y[i:i + n] * np.hanning(n)))[:int(top * n / R) + 2] for i in k]).T * 4 / n
    a.imshow(20 * np.log10(G + 1e-7), origin="lower", aspect="auto", cmap=CM, vmin=lo, vmax=hi, extent=(t0, t0 + G.shape[1] * h / R, 0, G.shape[0] * R / n), interpolation="antialiased"); a.set_xlim(t0, t1); a.set_ylim(0, top); a.tick_params(length=0)
def bar(a, t0, t1, y, s, c=ORANGE, dy=130, **k): a.plot([t0, t1], [y, y], color=c, lw=5, solid_capstyle="butt", clip_on=False); a.text((t0 + t1) / 2, y + dy, s, ha=k.get("ha", "center"), va="bottom", color=c, fontsize=k.get("fs", 25))
S = lambda t: f"0:{t:02d}" if t < 60 else f"1:{t - 60:02d}"
fig, ax = plt.subplots(3, 1, figsize=(10, 13.5), layout="constrained")
for a, t in zip(ax, (0, 26, 52)): spec(a, t, t + 26, 7000, 2048, 1024); a.set_ylim(0, 8300); a.set_yticks([1294, 4000, 6000], ["1,294 Hz", "4,000", "6,000"]); a.set_xticks(range(t, t + 27, 5), [S(q) for q in range(t, t + 27, 5)])
bar(ax[0], 0.03, 1.05, 7100, "handshake", ha="left"); ax[0].texts[-1].set_x(0); bar(ax[0], 9.12, 11.18, 7100, "patches"); bar(ax[0], 14.55, 16.35, 7100, "pause"); bar(ax[0], 25.0, 26, 7100, "tone", ha="right"); ax[0].texts[-1].set_x(26)
bar(ax[1], 33.5, 34.2, 7100, "pause", ha="right"); ax[1].texts[-1].set_x(34.2); bar(ax[1], 34.96, 36.31, 7100, "tones", ha="left"); ax[1].texts[-1].set_x(35); bar(ax[1], 43.2, 44, 7100, "pause"); bar(ax[1], 49.59, 50.85, 7100, "tones"); bar(ax[1], 26, 26.9, 7100, "tone", ha="left"); ax[1].texts[-1].set_x(26)
bar(ax[2], 71.93, 72.36, 7100, "drop", ha="right"); ax[2].texts[-1].set_x(72.8); bar(ax[2], 74.07, 75.13, 7100, "handshake", ha="left"); ax[2].texts[-1].set_x(73.4)
fig.savefig(OUT + "map.png", dpi=100); plt.close(fig)
fig, ax = plt.subplots(2, 1, figsize=(10, 10.5), layout="constrained")
for a, t0, lab in ((ax[0], 34.7, "0:34.7 to 0:36.7"), (ax[1], 49.3, "0:49.3 to 0:51.3")): spec(a, t0, t0 + 2, 6600, 1024, 110); a.set_title(lab, loc="left", fontsize=28); a.set_yticks([1294, 2000, 3170, 5070], ["1,294 Hz", "2,000", "3,170", "5,070"]); a.set_xticks(np.arange(t0 + .3, t0 + 2.01, .5), [f"0:{v:04.1f}" for v in np.arange(t0 + .3, t0 + 2.01, .5)])
fig.savefig(OUT + "tones.png", dpi=100); plt.close(fig)
fig, a = plt.subplots(figsize=(10, 6.2), layout="constrained"); spec(a, 8.3, 12.3, 5000, 1024, 220, -58, -20); a.set_ylim(0, 5200); a.set_yticks([1294, 3000, 5000], ["1,294 Hz", "3,000", "5,000"]); a.set_xticks([9, 10, 11, 12], ["0:09", "0:10", "0:11", "0:12"])
for p, q in ((9.12, 9.46), (10.30, 10.92), (11.04, 11.18)): bar(a, p, q, 5150, "")
fig.savefig(OUT + "patches.png", dpi=100); plt.close(fig)
# the handshake
HR = dec(O + "ZUFCHO*", 2)[int(2.81 * R):int(3.79 * R), 1]; H = bp(HR, 60, 3500); y = bp(x, 60, 3500)[:int(1.3 * R)]; i = int(ncc(y, H).argmax()); L = y[i:i + len(H)]; t = np.arange(len(H)) / R; made = np.clip((HR + .5 * np.sin(2 * np.pi * (TONE * t + .4))) * 4.54, -1, 1); M = bp(made, 60, 3500)
c = lambda u: u @ L / np.sqrt((u @ u) * (L @ L)); print(f"likeness to LONE's start: ZUFCHO's handshake {c(H):.3f}, with tone and overload {c(M):.3f}")
fig, ax = plt.subplots(3, 1, figsize=(10, 9.5), layout="constrained", sharex=True); s = slice(int(.70 * R), int(.71 * R))
for a, u, l, col in zip(ax, (H, L, M), ("ZUFCHO's handshake", "The same place in LONE", "ZUFCHO's, with tone and overload added here"), (DIM, ORANGE, BLUE)): a.plot((t[s] - .7) * 1000, u[s] / u[s].std(), color=col, lw=3.5); a.set_title(l, loc="left", fontsize=28); a.set_yticks([]); a.set_ylim(-2.7, 2.7); a.tick_params(length=0)
ax[2].set_xlabel("Milliseconds"); fig.savefig(OUT + "overload.png", dpi=100); plt.close(fig)
REF = .25 * x[2 * R:9 * R].std()
def save(n, u): f = int(.02 * R); u = u.copy(); u[:f] *= np.linspace(0, 1, f); u[-f:] *= np.linspace(1, 0, f); wf.write(W + "/s.wav", R, u.astype(np.float32)); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", W + "/s.wav", "-c:a", "libmp3lame", "-b:a", "128k", "-map_metadata", "-1", OUT + n + ".mp3"], check=True); print(n, round(len(u) / R, 1), "s, loudest", round(abs(u).max(), 3))
cut = lambda a, b: x[int(a * R):int(b * R)] * .25; q = lambda u: u / u.std() * REF; gap = np.zeros(R // 2)
save("pause", cut(13.5, 17.5)); save("tones", np.r_[cut(34.5, 36.8), gap, cut(49.1, 51.3)]); save("patches-posted", cut(8.3, 12.3))
T = np.arange(len(x)) / R; z = down(x, TONE, 8); hp = bp(x - np.real(z * np.exp(2j * np.pi * TONE * T)), 1700, 4000)[int(8.3 * R):int(12.3 * R)]; save("patches-filtered", q(hp)); save("handshake-pair", np.r_[cut(.03, 1.01), gap, q(made)])
from PIL import Image
for n in ("map", "tones", "patches", "overload"):   # fewer colours, smaller files; the orange is given a share of the palette
    im = Image.open(OUT + n + ".png").convert("RGB"); big = Image.new("RGB", (im.width, im.height + 200), ORANGE); big.paste(im, (0, 0)); im.quantize(palette=big.quantize(128), dither=Image.Dither.NONE).save(OUT + n + ".png", optimize=True)
