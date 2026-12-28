"""Pictures and sounds of the wiki page "The handshake", as rewritten on 25 December 2026. From the project folder, after spans.py and check.py:
  OMP_NUM_THREADS=1 nice python3 -B analysis/handshake-page/draw_page.py
page-look.png the sound; page-where.png which part each copy holds (spans.npz; JALVINSACH's two rows from ../jalvinsach-layers/handshake.txt); page-wave.png a hundredth of a second in five videos; page-tones.png the rebuilding; page-slid.png DDR DONE's end; page-rows.png loudness of the ten tones.
page-copies.mp3 seven copies in a row; page-distorted.mp3 five changed ones; page-jalvinsach.mp3 its two ends, played 51.4 times as fast. Every piece is set to one loudness; nothing else is changed except where said."""
import subprocess, sys, numpy as np
sys.path.insert(0, "analysis/handshake-page"); from check import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#5aa9ff", "#ff8a3d"; OUT = "analysis/handshake-page/"; CM = LinearSegmentedColormap.from_list("b", [BG, "#1757ac", "#338ced", "#9dc8f7", "#ffffff"])
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 25, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": BG})
def save(f, n): f.savefig(OUT + n, dpi=100); plt.close(f); print(n)
def spec(a, x, top, n=2756, rng=42):
    h = 110; q = np.pad(x, n // 2); G = np.array([np.abs(np.fft.rfft(q[i:i + n] * np.hanning(n), 16384)) for i in range(0, len(x), h)]).T; f = np.arange(G.shape[0]) * R / 16384; k = f <= top * 1.02; d = 20 * np.log10(G[k] + 1e-6); t = np.percentile(d, 99.7); a.pcolormesh(np.arange(G.shape[1]) * h / R, f[k], d, cmap=CM, vmin=t - rng, vmax=t, shading="nearest", rasterized=True); a.set_ylim(0, top); a.tick_params(length=0)
raw = read(one(O + "ZUFCHO*"), 2.6, 1.4)[:, 1]; hs = raw[int(.21 * R):int(1.2 * R)]
f, a = plt.subplots(figsize=(10, 8.6), layout="constrained"); spec(a, hs, 1150); a.set_xlim(-.01, 1.02); a.set_yticks([70, 186, 302, 492, 800, 1100], ["70 Hz", "186 Hz", "302 Hz", "492 Hz", "800 Hz", "1,100 Hz"]); a.set_xticks([0, .2, .4, .6, .8], ["0 s", "0.2", "0.4", "0.6", "0.8 s"]); a.axvline(.412, color=ORANGE, lw=3, ls=(0, (4, 3)))
for x, s in ((.2, "first part"), (.7, "second part")): a.text(x, 1.02, s, transform=a.get_xaxis_transform(), ha="center")
for y in (700, 250): a.add_patch(matplotlib.patches.Ellipse((.70, y), .17, 330, fill=False, ec=ORANGE, lw=3.5))
save(f, "page-look.png")
z = np.load(OUT + "spans.npz"); T = {n: z[f"a{i}"] for i, n in enumerate(z["names"])}; win = float(z["win"])
rows = [("ZUFCHO", "ZUFCHO"), ("CAB 267", "CAB, MUL (some)"), ("LONE, start", "LONE, start"), ("LONE, end", "LONE, 1:14"), ("574016, start", "574016, start"), ("DEPTH, sound 36, start", "DEPTH, piece 36"), ("DEPTH, sound 37, end", "DEPTH, piece 37"), ((.53, .96), "JALVINSACH, start"), ((.02, .471), "JALVINSACH, end"), ("HARVEST, start", "HARVEST, start"), ("HARVEST 0:57:04", "HARVEST, 0:57:04"), ("HARVEST 6:44:32", "HARVEST, 6:44:32"), ("RAPID, start", "RAPID, start"), ("RAPID 0:51", "RAPID, 0:51"), ("FOLD, start", "FOLD, start"), ("FOLD, end", "FOLD, end"), ("MOTH 0, start", "MOTH, start"), ("DUAL 0, start", "DUAL, start"), ("DUAL 0, end", "DUAL, 1:06:00"), ("DDR DONE, start", "DDR DONE, start"), ("RUN, start", "RUN, start")]
f, a = plt.subplots(figsize=(10, 14.5), layout="constrained")
for i, (k, lab) in enumerate(rows):
    if isinstance(k, tuple): a.barh(i, k[1] - k[0], .6, k[0], color=CM(.93)); continue
    v = T[k]; a.pcolormesh(np.linspace(0, .98 - win, len(v)) + win / 2, [i - .3, i + .3], np.array([np.clip(np.nan_to_num(v), 0, 1)] * 2), cmap=CM, vmin=.35, vmax=1, shading="gouraud", rasterized=True)
a.set_yticks(range(len(rows)), [r[1] for r in rows]); a.set_ylim(len(rows) - .4, -.6); a.set_xlim(0, .98); a.axvline(.412, color=ORANGE, lw=3, ls=(0, (4, 3))); a.set_xticks([.03, .412, .8], ["0 s", "0.41 s", "0.8 s"]); a.tick_params(length=0); a.xaxis.tick_top(); save(f, "page-where.png")
D = [("ZUFCHO", one(O + "ZUFCHO*"), 1, 2.81), ("CAB 267", one(A + "Twitter/CAB series/*CAB 267 -*"), 0, 2.52), ("HARVEST, start", one(O + "*HARVEST*"), 0, 0), ("DUAL, 1:06:00", one(Y + "*DUAL 0*"), 0, 3960.18 - .51), ("RUN, start", one(A + "Third YouTube/*RUN*"), 0, .22), ("LOVE: no copy", one(O + "LOVE-*"), 0, 50)]
zz = band(raw); p = zz[int(.21 * R) + int(.6 * R):int(.21 * R) + int(.9 * R)]; f, ax = plt.subplots(len(D), 1, figsize=(10, 11.5), layout="constrained")
for a, (n, q, c, t) in zip(ax, D):
    x = band(read(q, max(0, t - .1), 10 if "no copy" in n else 1.6)[:, c]); s = slide(x, p); i = int(np.abs(s).argmax()); y = x[i:i + int(.015 * R)] * np.sign(s[i]); a.plot(np.arange(len(y)) / R * 1000, y / abs(y).max(), color=ORANGE if "no copy" in n else INK, lw=3); a.set_title(n, loc="left", fontsize=25, color=ORANGE if "no copy" in n else INK); a.set_yticks([]); a.set_xticks([]); a.set_xlim(0, 15); print(n, "likeness of the 0.3 s around", round(abs(float(s[i])), 3))
ax[-1].set_xticks([0, 5, 10, 14.3], ["0", "5", "10", "15 ms"]); save(f, "page-wave.png")
q = np.load("analysis/signals/part2/hs_picture.npz"); t = np.arange(int(1.02 * R)) / R; m = sum(np.interp(t, q["T"], e) * np.cos(2 * np.pi * u * t + w) for e, u, w in zip(q["A"], q["F"], q["P"]))[int(.03 * R):int(1.02 * R)]
f, ax = plt.subplots(3, 1, figsize=(10, 14.5), layout="constrained", sharex=True)
for a, x, s in zip(ax, (hs, np.clip(m, -1, 1), m / abs(m).max()), ("ZUFCHO", "Rebuilt: ten tones, tops cut off", "Rebuilt: the same, tops not cut off")): spec(a, x, 1150); a.set_yticks([492, 1000], ["492 Hz", "1,000 Hz"]); a.set_title(s, loc="left", fontsize=25)
ax[2].set_xticks([0, .2, .4, .6, .8], ["0 s", "0.2", "0.4", "0.6", "0.8 s"]); save(f, "page-tones.png")
d = read(one(A + "Twitter/*DDR*"), 13.36)[:, 0]; f, ax = plt.subplots(1, 2, figsize=(10, 6.6), layout="constrained", sharey=True, width_ratios=[.98, .75])
for a, x, s in zip(ax, (hs, d), ("The handshake", "DDR DONE, end")): spec(a, x, 1150, 2048); a.set_title(s, loc="left", fontsize=25); a.set_xticks([0, .5], ["0 s", "0.5 s"])
ax[0].set_yticks([492, 1000], ["492 Hz", "1,000 Hz"]); save(f, "page-slid.png")
L = [l.split() for l in open("analysis/signals/part2/hs_picture.txt")][:10]; V = np.array([[float(x) for x in l[1:]] for l in L]); f, a = plt.subplots(figsize=(10, 6.6), layout="constrained"); a.imshow(V, cmap="gray", aspect="auto", extent=(0, 1.02, 10, 0), interpolation="nearest"); a.set_yticks(np.arange(10) + .5, ["%.0f Hz" % float(l[0]) for l in L]); a.set_xticks([0.02, .5, .97], ["0 s", "0.5 s", "1 s"]); a.tick_params(length=0); save(f, "page-rows.png")
def mp3(P, n, gap=.7): x = np.concatenate([np.r_[y / np.sqrt((y ** 2).mean()) * .16, np.zeros(int(gap * R))] for y in P]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-b:a", "128k", OUT + n], input=np.r_[np.zeros(R // 5), np.clip(x, -1, 1)].astype(np.float32).tobytes(), check=True); print(n, round(len(x) / R, 1), "s")
c = lambda p, t, d, ch=0: read(p, t, d)[:, ch]; H, F_, RP, DU = one(O + "*HARVEST*"), one(O + "*FOLD*"), one(O + "*RAPID*"), one(Y + "*DUAL 0*")
mp3([hs, c(D[1][1], 2.52, .97), c(one(A + "Twitter/♐574016*"), .1, .25), c(H, .06, .57), c(DU, 0, .49), c(one(A + "Twitter/*DDR*"), .23, .98), c(D[4][1], .22, .98)], "page-copies.mp3")
mp3([c(one(O + "LONE*"), .03, .98), c(H, 24272.41, .41), c(RP, .04, .4), c(RP, 51.16, .56), c(F_, .04, .41), c(one(Y + "*MOTH 0-*"), .02, .49, 1)], "page-distorted.mp3")
def quick(t, d):   # one value for each of the 933.5705 a second, the mean of the middle of its time, then as sound at 48,000 a second
    x = read(one(O + "*JALVINSACH*"), t, d, 48000)[:, 0]; s = 48000 / 933.5705; y = np.array([x[int(k * s + s * .25):int(k * s + s * .75)].mean() for k in range(int(len(x) / s) - 1)]); return np.interp(np.arange(0, len(y) - 1, 48000 / R), np.arange(len(y)), y)
mp3([quick(1.2, 24), quick(8299.9, 24.8)], "page-jalvinsach.mp3")
