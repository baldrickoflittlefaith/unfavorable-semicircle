"""Pictures and sounds for ten pages of the wiki, drawn from the saved videos. From the project folder:
  OMP_NUM_THREADS=1 nice python3 -B analysis/sound-pages/draw.py [name ...]
Names: per quot or-phone love tune limit retio tones lock doom sounds. Without a name, all. Writes beside this file; the LOCK numbers go to lock.txt."""
import sys, subprocess, numpy as np
sys.path[:0] = ["analysis/sound-pages", "analysis/love-sound"]; from facts import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
BG, INK, DIM, BLUE, ORANGE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#338ced", "#e76624"; OUT = "analysis/sound-pages/"; want = sys.argv[1:]
plt.rcParams.update({"font.family": "Noto Sans", "font.size": 18, "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": "#444"})
def do(n): return not want or n in want
def save(fig, n): fig.savefig(OUT + n, dpi=100); plt.close(fig)
def grid(ims, titles, cols, name, w=10, size=17, extra=.36):
    r = -(-len(ims) // cols); s = w / cols; fig, ax = plt.subplots(r, cols, figsize=(w, r * (s + extra)), layout="constrained", squeeze=False)
    for a in ax.flat: a.axis("off")
    for a, i, t in zip(ax.flat, ims, titles): a.imshow(i, interpolation="nearest"); a.set_title(t, fontsize=size, loc="left", pad=4)
    save(fig, name)
if do("per"):
    p = frames(one(O1 + "*PER*"), 16, 16); k = [6, 7, 10, 16, 19, 22, 25, 28, 34, 37, 45, 46]; grid([p[i] for i in k], [f"frame {i + 1}" for i in k], 4, "per.png")
if do("quot"):
    q = frames(one(O1 + "*QUOT*"), 50, 50); k = [0, 6, 60, 71, 114, 120]; grid([np.clip(q[i].astype(float) * 2.5, 0, 255).astype(np.uint8) for i in k], [f"frame {i + 1}" for i in k], 3, "quot.png")
if do("love"):
    q = frames(one(O2 + "LOVE*"), 32, 32); k = [0, 40, 48, 70, 90, 150, 250, 350, 420, 460, 560, 660]; grid([q[i] for i in k], ["%.1f s" % (i / 30) for i in k], 4, "love.png")
if do("retio"):
    q = frames(one(O2 + "RETIO*"), 16, 16); j = np.abs(np.diff(q.astype(float), axis=0)).mean((1, 2, 3)); c = np.r_[0, np.flatnonzero(j > 25) + 1, len(q)]; k = [(a + b) // 2 for a, b in zip(c, c[1:])]; grid([q[i] for i in k], ["%d:%02d" % divmod(int(a / 30), 60) for a in c[:-1]], 8, "retio.png", size=15, extra=.3)
if do("limit"):
    T = [l.rstrip("\n").split("\t") for l in open("analysis/flash-timing/limit-sounds.tsv")][1:]; fig, a = plt.subplots(figsize=(10, 5.2), layout="constrained"); side = {**{i: "left" for i in [*range(1, 12), *range(19, 25)]}, 12: "both", **{i: "right" for i in range(13, 19)}}
    for i, r in enumerate(T, 1):
        s, d = float(r[9]) / 60, float(r[3]) / 60; twice = i < 7 or i > 18; y = {"left": 1, "right": 0, "both": 0}[side[i]]; a.add_patch(plt.Rectangle((s, y + .1), max(d, .22), 1.8 if i == 12 else .8, color=ORANGE if twice else BLUE))
    a.set_xlim(0, 60); a.set_ylim(0, 2.35); a.set_yticks([.5, 1.5], ["right", "left"]); a.set_xticks(range(0, 61, 10)); a.set_xlabel("minutes"); a.tick_params(length=0); a.text(17, 2.1, "sounds 1 to 6", color=ORANGE, ha="center"); a.text(53, 2.1, "the same again", color=ORANGE, ha="center"); a.text(32, 2.1, "heard once", color=BLUE, ha="center"); save(fig, "limit-sounds.png")
if do("tones"):
    L = [l.split() for l in open("analysis/signals/part2/hs_picture.txt")][:10]; f = [float(l[0]) for l in L]; V = np.array([[float(x) for x in l[1:]] for l in L]); fig, a = plt.subplots(figsize=(10, 5), layout="constrained"); a.imshow(V, cmap="gray", aspect="auto", extent=(0, 1.02, 10, 0), interpolation="nearest"); a.set_yticks(np.arange(10) + .5, ["%.0f Hz" % x for x in f]); a.set_xticks([0, .2, .4, .6, .8, 1], ["0 s", "0.2 s", "0.4 s", "0.6 s", "0.8 s", "1 s"]); a.tick_params(length=0); save(fig, "tones.png")
if do("tune"):
    import song; from scipy import signal as sg; from scipy.ndimage import median_filter as mf
    y = sg.resample_poly(song.sides(sound(one(O2 + "LOVE*"))[:, 0].astype(np.float32), True), 1, 16); sr = 44100 / 16; g = np.arange(-13, 8, .25); S = []
    for t0 in (0., 27.29, 68.22):
        i = int(round(t0 * sr)); f, t, Z = sg.stft(y[i:i + int(13.6 * sr)], sr, nperseg=768, noverlap=704, nfft=8192); P = np.log(np.abs(Z) ** 2 + 1e-7); n = 12 * np.log2(np.maximum(f, 1) / 440); S.append(np.array([P[np.argmin(np.abs(n - v))] for v in g]))
    k = min(s.shape[1] for s in S); S = np.stack([s[:, :k] for s in S]); ok = S.max(1) > -9; M = (S * ok[:, None]).sum(0) / np.maximum(ok.sum(0), 1); fig, ax = plt.subplots(4, 1, figsize=(10, 13), layout="constrained", sharex=True)
    for a, q, ti in zip(ax, [*S, M], ("From 0:00", "From 0:27.3", "From 1:08.2", "Average of the three")):
        a.pcolormesh(t[:k], g, q - mf(q, (41, 1)), vmin=0, vmax=3.2, cmap="magma", rasterized=True); a.set_title(ti, loc="left", fontsize=20); a.set_yticks([-12, -8, 0, 4], ["A3", "C#4", "A4", "C#5"]); a.tick_params(length=0)
    ax[3].set_xticks([0, 4, 8, 12], ["0 s", "4 s", "8 s", "12 s"]); save(fig, "tune.png")
if do("lock"):
    f = one(O1 + "♐LOCK*"); x = sound(f, 0, 181, rate=48000, ch=2)[:, 0]; x = x[34:]; m = x[:len(x) // 128 * 128].reshape(-1, 128).max(1); h = m[int(35 * 375):int(95 * 375)]
    def rows(v, w): v = v[:len(v) // w * w].reshape(-1, w); return np.corrcoef(v[:-1].ravel(), v[1:].ravel())[0, 1]
    w = {k: rows(h, k) for k in range(60, 400)}; b = max(w, key=w.get); open(OUT + "lock.txt", "w").write("LOCK, left channel, 0:35 to 1:35, highest of every 128 samples. Likeness of neighbouring rows: best at %d (%.2f); at 250 %.2f; best over ten away %.2f\n" % (b, w[b], w[250], max(v for k, v in w.items() if abs(k - b) > 10)))
    im = m[:256 * (len(m) // 256)].reshape(-1, 256); im = np.roll(im, 55, 1)[:, ::-1]; lo, hi = np.percentile(im, [2, 98]); at = 40 * 375; at -= at % 256; seg = x[at * 128:(at + 13) * 128]; pk = m[at:at + 13]
    fig = plt.figure(figsize=(10, 9.6), layout="constrained"); G = fig.add_gridspec(3, 2, height_ratios=[2.6, .55, 5]); a = fig.add_subplot(G[0, :]); a.plot(np.arange(len(seg)) / 128, seg, color=BLUE, lw=2); a.plot([np.argmax(seg[i * 128:i * 128 + 128]) / 128 + i for i in range(13)], pk, "o", color=ORANGE, ms=8); a.set_xlim(0, 13); a.set_xticks([]); a.set_yticks([]); a.set_title("1. The sound at 0:40, 0.035 seconds", loc="left", fontsize=20)
    a = fig.add_subplot(G[1, :]); a.imshow(pk[None], cmap="gray_r", vmin=lo, vmax=hi, aspect="auto", interpolation="nearest"); a.axis("off"); a.set_title("2. One peak, one pixel. High peaks are dark", loc="left", fontsize=20)
    a = fig.add_subplot(G[2, 0]); a.imshow(im, cmap="gray_r", vmin=lo, vmax=hi, interpolation="nearest"); a.axis("off"); a.set_title("3. Rows of 256, mirrored", loc="left", fontsize=20); src = Image.open("analysis/lock-page/sound-picture.png").convert("RGB"); ic = src.crop((1018, 104, 1417, 501)); a = fig.add_subplot(G[2, 1]); a.imshow(ic); a.axis("off"); a.set_title("The Hearthstone icon", loc="left", fontsize=20); save(fig, "lock.png")
if do("doom"):
    s = Image.open("analysis/lock-icons/lock-and-doom3.png").convert("RGB"); q = np.asarray(s).astype(int); dark = (q < 250).any(2)
    def runs(v): e = np.flatnonzero(np.diff(np.r_[0, v, 0])); return [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a > 250]
    R_ = runs(dark.mean(1) > .5); C_ = runs(dark.mean(0) > .5); print(R_, C_); grid([np.asarray(s)[a + 2:b - 2, c + 2:d - 2] for a, b in R_ for c, d in C_], ["Cube, LOCK", "Wheel, LOCK", "Star, LOCK", "ccrgb.bmp", "cchsb.bmp", "doom.ico"], 3, "doom.png", size=20, extra=.45)
if do("sounds"):
    for n, f, t, d, v in (("per", O1 + "*PER*", 0, 15.4, .4), ("quot", O1 + "*QUOT*", 0, 10.4, .8), ("retio", O2 + "RETIO*", 28, 20, .7), ("love", O2 + "LOVE*", 0, 15, .2)):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t), "-t", str(d), "-i", one(f), "-vn", "-filter:a", f"volume={v}", "-ac", "1", "-ar", "44100", "-b:a", "96k", "-map_metadata", "-1", OUT + n + ".mp3"], check=True)
if do("or-phone"):   # Stekapinko's recording of a phone: the upper part of the screen, where the video plays, at 0, 2 and 6 seconds
    f = "sources/community-wiki/docs/OR-101-mobile-playback.mp4"; P = [np.frombuffer(run("-ss", str(t), "-i", f, "-frames:v", "1", "-vf", "crop=1280:1240:0:0,scale=480:-2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"), np.uint8).reshape(-1, 480, 3) for t in (0, 2, 6)]
    grid(P, ["0 s", "2 s", "6 s"], 3, "or-phone.png", size=20, extra=.4)
