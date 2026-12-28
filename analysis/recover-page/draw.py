"""The five drawings and two clips of the page RECOVER.   nice python3 -B draw.py RECOVER.webm RECOVER.mp4 tones.npz OUTDIR      (tones.npz is written by tones.py)"""
import sys, subprocess, resource, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import rotate
from scipy.signal import resample, resample_poly
resource.setrlimit(resource.RLIMIT_AS, (3 << 30,) * 2); W, M, K, O = sys.argv[1:5]; ff = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i"]
film = np.frombuffer(subprocess.run(ff + [M, "-map", "0:v:0", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 52, 52, 3)
y = np.frombuffer(subprocess.run(ff + [W, "-vn", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2).astype(float); g = film.astype(float).mean(3)
BG = "#0c0c0c"; FG = "#e6e6e6"; A = "#6ab0ff"; B = "#ffb45a"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": "#666", "font.size": 25, "axes.linewidth": 1.5})
def im(a, m, t): a.imshow(m, interpolation="nearest", cmap="gray", vmin=0, vmax=255); a.set_title(t, fontsize=25, pad=8); a.set_xticks([]); a.set_yticks([])
f, a = plt.subplots(3, 3, figsize=(10, 11.8)); L = [(5, "0 to 16"), (18, "17 to 19"), (30, "20 to 39"), (47, "40 to 59"), (70, "60 to 79"), (85, "80 to 99"), (107, "100 to 119"), (120, "120 to 139"), (150, "140 to 153")]
for q, (k, t) in zip(a.flat, L): im(q, film[k], t)
f.subplots_adjust(0.01, .01, .99, .95, .06, .17); f.savefig(O + "/parts.png", dpi=100); plt.close(f)
s = np.median(g[:17], 0); big = np.repeat(s[:, 26:27], 160, 1); r = rotate(np.kron(np.pad(big, ((54, 54), (0, 0)))[:160], np.ones((4, 4))), -45, reshape=False, order=1); c = 320; r = r[c - 104:c + 104, c - 104:c + 104].reshape(52, 4, 52, 4).mean((1, 3))
print("turned still against frames 17 to 19: likeness of the whole pictures %.3f; against 20 to 39 %.3f, 140 to 153 %.3f" % tuple(np.corrcoef(r.ravel(), np.median(g[u:v], 0).ravel())[0, 1] for u, v in ((17, 20), (20, 40), (140, 154))))
f, a = plt.subplots(2, 2, figsize=(10, 11)); im(a[0, 0], s, "Frames 0 to 16"); im(a[0, 1], r, "The same, turned 45°"); im(a[1, 0], np.median(g[17:20], 0), "Frames 17 to 19"); im(a[1, 1], np.median(g[140:154], 0), "Frames 140 to 153"); f.subplots_adjust(.01, .01, .99, .94, .05, .12); f.savefig(O + "/turn.png", dpi=100); plt.close(f)
k = np.array([1] + [np.corrcoef(g[i].ravel(), g[i - 1].ravel())[0, 1] for i in range(1, 208)])
f, a = plt.subplots(2, 1, figsize=(10, 8.4), sharex=True, gridspec_kw={"height_ratios": [2, 1]}); a[0].bar(range(208), 1 - k, 1.6, color=FG); a[0].set_ylabel("change of picture"); a[0].set_xticks(range(0, 208, 20)); a[0].grid(axis="x", color="#555"); a[0].set_yticks([0, .5, 1]); a[0].set_xlim(-2, 209)
t = np.arange(len(y)) / 44100 * 30; a[1].plot(t[::8], y[::8, 1], lw=.5, color=B); a[1].plot(t[::8], y[::8, 0] * 5, lw=2, color=A); a[1].set_ylabel("sound"); a[1].set_yticks([]); a[1].set_xlabel("frame, 30 a second"); a[1].tick_params(labelsize=21); a[1].grid(axis="x", color="#555"); f.tight_layout(); f.savefig(O + "/cuts.png", dpi=100); plt.close(f)
z = np.load(K); u, v = z["copy1"], z["copy2"]; w = resample(v, 110); n = lambda q: (q - q.mean()) / q.std(); sh = max(range(110), key=lambda j: np.dot(n(np.roll(w, j)), n(resample(resample(u, 54), 110))))
f, a = plt.subplots(2, 1, figsize=(10, 8.4)); a[0].plot(np.arange(110), u, color=B, lw=4); a[0].set_title("First tone, 110 samples", fontsize=25); a[1].plot(np.arange(110) / 110 * 54, np.roll(w, sh), color=B, lw=4); a[1].set_title("Second tone, 54 samples", fontsize=25)
for q in a: q.set_ylabel("height, bytes")
a[1].set_xlabel("sample"); f.tight_layout(); f.savefig(O + "/one-turn.png", dpi=100); plt.close(f)
r = np.mean([y[531 + j * 76265:531 + (j + 1) * 76265, 0] for j in (1, 2)], 0); e = np.convolve(np.pad(r, 44, "edge"), np.ones(89) / 89, "valid") / .00216; t = np.arange(len(r)) / 44100
f, a = plt.subplots(2, 1, figsize=(10, 10.5)); a[0].plot(t, r / .00216, color=A, lw=3); a[0].set_title("One round", fontsize=25); a[1].plot(t, e, color=A, lw=3); a[1].set_xlim(0, .41); a[1].set_ylim(3, 17.5); a[1].set_yticks(range(4, 18, 2)); a[1].set_yticks(range(3, 18), minor=True); a[1].grid(which="both", axis="y", color="#444"); a[1].set_title("Its first 0.4 seconds", fontsize=25); a[1].set_xlabel("seconds")
for q in a: q.set_ylabel("height, steps")
f.tight_layout(); f.savefig(O + "/stairs.png", dpi=100); plt.close(f)
def mp3(x, name): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "128k", O + "/" + name], input=x.astype("<f4").tobytes())
t1 = y[421:23100, 1] * .3; t2 = y[229243:256450, 1]; t2 = (t2 - np.mean(t2[1000:-1000])) * .3 * .477 / .201; h = np.zeros(13230); fade = lambda q: q * np.minimum(1, np.minimum(np.arange(len(q)), np.arange(len(q))[::-1]) / 400)
mp3(np.r_[fade(t1), h, fade(t2), h, h, fade(t1), h, fade(resample_poly(t2, 110, 54))], "tones.mp3")
