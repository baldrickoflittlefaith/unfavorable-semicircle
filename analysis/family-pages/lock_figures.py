"""The drawings on LOCK's page. Same inputs as lock_steps.py, run the same way:
  nice python3 -B analysis/family-pages/lock_figures.py LOCK.f32 DOOM3.exe"""
import sys, struct, subprocess, glob; sys.path[:0] = ["analysis/diagrams-sound", "analysis/lock-icons"]
from look import *; from decode import picture, slots, up
from PIL import Image
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); exe = np.fromfile(sys.argv[2], np.uint8); N = len(exe); OUT = "analysis/family-pages/"; PER = 32.69783; T0 = 2.6408
left = lambda a, b: np.asarray(S[a:b, 0], float)
def save(f, n): f.savefig(OUT + n, dpi=70); plt.close(f)
def img(a, d, **k): a.imshow(d, interpolation="nearest", **k); return bare(a)

# 1. frames to picture
V = np.fromfile("viewer/composites/one-offs/lock.rgb", np.uint8).reshape(-1, 3); n = len(V); P = np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB"))
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{25000 / 30 - .001:.4f}", "-i", glob.glob("one-offs/first-channel/*LOCK-P5*")[0], "-frames:v", "8", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 50, 50, 3)
f = plt.figure(figsize=(20, 27)); g = f.add_gridspec(4, 8, height_ratios=(2.2, .55, 9, 9), hspace=.13, wspace=.06, left=.02, right=.98, top=.965, bottom=.01)
for i in range(8): a = img(f.add_subplot(g[0, i]), F[i]); a.set_title(f"{25000 + i}", fontsize=24)
f.text(.02, .985, "1. Eight frames of the video, enlarged, with their numbers", fontsize=27)
a = img(f.add_subplot(g[1, :]), V[None, 25000:25008], aspect="auto"); a.set_title("2. One pixel for each frame", loc="left", fontsize=27)
def rows(w): r = n // w; return V[:r * w].reshape(r, w, 3)
full = np.zeros((62500, 3), np.uint8); full[:] = (231, 102, 36); k = np.floor(np.arange(n) * 19 / 15 + .35).astype(int); full[k] = V
br = lambda q: np.clip(q.astype(float) * 1.5, 0, 255).astype(np.uint8)
for (r, c), q, t in zip(((2, 0), (2, 4), (3, 0), (3, 4)), (br(rows(190)), br(rows(197)), full.reshape(250, 250, 3), br(P)), ("3. 190 frames to a row", "4. 197 frames to a row", "5. 250 to a row, lost pixels orange", "6. The copy posted in 2022")):
    a = img(f.add_subplot(g[r, c:c + 4]), q, aspect="auto"); a.set_title(t, loc="left", fontsize=27)
save(f, "lock-frames-to-picture.png")

# 2. the wave, its peaks, the icon
x = left(64, 64 + 264 * 256 * 128).reshape(-1, 128); peak = x.max(1); pic = np.roll(peak.reshape(264, 256), 55, 1); icon = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("L"))
f = plt.figure(figsize=(20, 27)); g = f.add_gridspec(4, 2, height_ratios=(5, .9, 9.6, 9.6), hspace=.16, wspace=.05, left=.07, right=.98, top=.965, bottom=.01); k0 = 60 * 375; w = x[k0:k0 + 14]; p = peak[k0:k0 + 14]
a = f.add_subplot(g[0, :]); a.plot(np.arange(14 * 128) / 128, w.ravel(), color=BLUE, lw=3); a.plot([w[i].argmax() / 128 + i for i in range(14)], p, "o", color=ORANGE, ms=13); a.axhline(0, color=FAINT); a.set_xlim(0, 14); a.set_ylim(-.3, .86); a.set_xticks([]); a.set_title("1. The wave at 1:00, 0.037 seconds, and its peaks", loc="left", fontsize=27); [a.spines[q].set_visible(False) for q in ("top", "right", "bottom")]
for i, q in enumerate(p): a.text(i + w[i].argmax() / 128, q + .05, f"{q:.2f}", ha="center", fontsize=23)
a = img(f.add_subplot(g[1, :]), p[None], cmap="gray", vmin=0, vmax=1, aspect="auto"); a.set_title("2. Each peak as one pixel, high as light", loc="left", fontsize=27)
for c, q, t, m, top in ((g[2, 0], pic, "3. The first 180 seconds, 256 to a row", "gray", 1), (g[2, 1], pic[:, ::-1], "4. Mirrored", "gray", 1), (g[3, 0], pic[:, ::-1], "5. Light and dark exchanged", "gray_r", 1), (g[3, 1], icon, "6. The Hearthstone icon, in gray", "gray", 255)): a = img(f.add_subplot(c), q, cmap=m, vmin=0, vmax=top, aspect="auto"); a.set_title(t, loc="left", fontsize=27)
save(f, "lock-sound-to-icon.png")

# the sizes of the icon: lock_colour_sizes.py and lock_small_sizes.py

# 4. bytes of the program beside the wave
p0, L = 3910000, 20000; at = T0 + (N - p0 - L) * PER / R; off = 9000; m = 60; fast = lambda v: v - np.convolve(v, np.ones(9) / 9, "same")
by = exe[p0:p0 + L][::-1].astype(float); s = int(at * R) - 2; q = left(s, s + int(L * PER) + 40); c = np.r_[0, np.cumsum(q)]; e = at * R - s + np.arange(L + 1) * PER; v = np.diff(np.interp(e, np.arange(len(c)), c)) / PER
best = max(range(-6, 7), key=lambda j: np.corrcoef(np.roll(fast(by), j), fast(v))[0, 1]); print("bytes against wave: best shift", best, "bytes, likeness", round(np.corrcoef(np.roll(fast(by), best), fast(v))[0, 1], 3), "at", round(at, 2), "s")
f, ax = plt.subplots(3, 1, figsize=(20, 15)); f.subplots_adjust(.07, .06, .985, .94, hspace=.42); sl = slice(off, off + m); X = np.arange(m)
ax[0].bar(X, np.roll(by, best)[sl], .85, color=ORANGE); ax[0].set_title(f"1. {m} bytes of DOOM3.exe, last first (values 0 to 255)", loc="left", fontsize=27)
ax[1].step(X, np.roll(fast(by), best)[sl], where="mid", color=ORANGE, lw=3); ax[1].set_title("2. The same less the average of the nine around each", loc="left", fontsize=27)
ax[2].step(X, fast(v)[sl], where="mid", color=BLUE, lw=3); ax[2].set_title(f"3. LOCK, left channel, {int((at + off * PER / R) // 60)}:{(at + off * PER / R) % 60:05.2f}, one value for each 32.698 samples, treated alike", loc="left", fontsize=27); print("the drawing holds bytes", p0 + L - 1 - off + best, "down to", p0 + L - off + best - m, "of the program:", np.roll(by, best)[sl].astype(int).tolist())
for a in ax: a.set_xlim(-1, m); [a.spines[q].set_visible(False) for q in ("top", "right")]; a.axhline(0, color=FAINT)
save(f, "lock-bytes-to-wave.png")

# 5. cube, ball and star: grey rows, decoded, the program's own bytes. The filter is learned on 1220 to 1280 s, which holds no picture
rev = exe[::-1].astype(float)
def cut(t, secs): a = max(0, int(t * R)); return left(a, a + int(secs * R)), a
LL = 24; k = int((1220 - T0) * R / PER); nn = int(60 * R / PER); z, a0 = cut(1219, 63); y = slots(z, T0 * R + k * PER - a0, nn, PER); u = up(rev[k:k + nn] - rev[k:k + nn].mean()); A = np.stack([np.roll(u, j) for j in range(-LL, LL + 1)], 1); G = A.T @ A; w = np.linalg.solve(G + np.eye(49) * 1e-5 * np.trace(G) / 49, A.T @ (y - y.mean()))
f, ax = plt.subplots(3, 3, figsize=(20, 21)); f.subplots_adjust(.01, .01, .99, .955, .03, .09); E = exe.tobytes()
for i, (nm, W, H2, bits, H) in enumerate((("Cube", 190, 190, 24, 190), ("Ball", 202, 201, 24, 201), ("Star", 48, 96, 32, 48))):
    c = bits // 8; row = (W * c + 3) // 4 * 4; p = E.find(struct.pack("<IiiHH", 40, W, H2, 1, bits)) + 40; t = T0 + (N - p - H * row) * PER / R; z, a0 = cut(t - 1, H * row * PER / R + 2); st = t * R - a0; cc = np.r_[0, np.cumsum(z)]
    e = st + (np.arange(H)[:, None] * row + row - W * c + np.arange(W + 1) * c) * PER; gr = np.diff(np.interp(e, np.arange(len(cc)), cc), axis=1)[:, ::-1]; lo, hi = np.percentile(gr, (2, 98)); img(ax[0, i], gr, cmap="gray", vmin=lo, vmax=hi).set_title(f"{nm}: one gray a pixel", loc="left", fontsize=27)
    d, ex = picture(z, w, st, H, W, c, PER, .1, 3); d = d[:, ::-1, -3:]; lo, hi = np.percentile(d, (1, 99)); img(ax[1, i], ((d - lo) / (hi - lo)).clip(0, 1)).set_title("Decoded to colors", loc="left", fontsize=27)
    T = np.frombuffer(E[p:p + H * row], np.uint8).reshape(H, row)[::-1, :W * c].reshape(H, W, c)[..., 2::-1]; img(ax[2, i], T).set_title("Bytes of DOOM3.exe", loc="left", fontsize=27)
    print(nm, "starts", round(t, 2), "s; likeness of decoded red, green, blue to the program's", [round(float(np.corrcoef(d[..., q].ravel(), T[..., q].ravel())[0, 1]), 3) for q in range(3)], "; share of the wave explained", round(ex, 3))
save(f, "lock-cube-ball-star.png")

# 6. right channel: a block, its repeats, one change
B = 11815.4; j0 = 5090; s = int((j0 * B) + 72 * B / 160); q = np.asarray(S[s:s + int(9 * B), 1], float); f, ax = plt.subplots(2, 1, figsize=(20, 13), height_ratios=(1, 1.5)); f.subplots_adjust(.06, .07, .985, .94, hspace=.3); tt = np.arange(len(q)) / B
ax[0].plot(tt[::8], q[::8], color=BLUE, lw=1.5); ax[0].set_xlim(0, 9); ax[0].set_xticks(range(10)); ax[0].grid(axis="x", color=ORANGE, lw=1.5); ax[0].set_title(f"1. LOCK, right channel, {s / R // 60:.0f}:{s / R % 60:05.2f}, nine blocks of 11,815.4 samples", loc="left", fontsize=27)
for i in range(9): a = int(i * B); ax[1].plot(np.arange(int(B)) / B * 160, q[a:a + int(B)] - 1.3 * i, color=BLUE, lw=2); ax[1].text(-1.5, -1.3 * i, i + 1, ha="right", va="center", fontsize=23)
ax[1].set_xlim(0, 160); ax[1].set_yticks([]); ax[1].set_xticks(range(0, 161, 40)); ax[1].set_title("2. The nine blocks one below another; the width is 160 old samples", loc="left", fontsize=27)
for a in ax: [a.spines[z].set_visible(False) for z in ("top", "right")]
save(f, "lock-right-blocks.png")
