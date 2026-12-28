"""Draws the four figures made for the page on LOCK's soundtrack and cuts its three clips. From the project's top folder:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -B analysis/lock-sound-page/walk/figures.py LOCK.f32"""
import sys, subprocess, glob, numpy as np; sys.path.insert(0, "analysis/shorter-pages")
from kit import *
OUT = "analysis/lock-sound-page/walk/"; R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); SEE = "#d8d8d5"; RED = "#ff6b5e"; GREY = "#3a3a3a"
def keep(im, n): im.save(OUT + n, optimize=True); print(n, im.size)
b = np.asarray(S[58480:58480 + 256 * 256 * 128, 0], float).reshape(256, 256, 4, 32).mean(3); col = b[..., 1:] - b[..., :1]; lo, hi = np.percentile(col, (4, 96)); shade = lambda c: ((c - lo) / (hi - lo)).clip(0, 1) * 255; pic = shade(col)

# 1. From the wave to pixels: five pixels of row 100, where the colours change
r = 100; k0 = max(range(20, 230), key=lambda k: np.abs(np.diff(pic[r, k:k + 5], axis=0)).sum()); n = 5; at = 58480 + (r * 256 + k0) * 128; w = np.asarray(S[at:at + n * 128, 0], float); v = b[r, k0:k0 + n].ravel(); print("wave to pixels: row", r, "pixels", k0, "to", k0 + n - 1, "at", round(at / R, 3), "s; heights", v.round(2).tolist(), "colours", pic[r, k0:k0 + n].round().astype(int).tolist())
im, d = sheet(860); x0, x1 = 20, 980; X = lambda i: x0 + i / (n * 128) * (x1 - x0); T, B = 80, 420; mn, mx = min(w.min(), v.min()), max(w.max(), v.max()); Y = lambda h: B - (h - mn) / (mx - mn) * (B - T)
words(d, 20, 42, "1. The wave, and the average of every 32 samples")
for i, h in enumerate(v): c = (SEE, RED, GREEN, BLUE)[i % 4]; d.rectangle([X(i * 32) + 2, min(Y(h), Y(mn)), X(i * 32 + 32) - 2, Y(mn)], fill=tuple(int(int(c[j:j + 2], 16) * .45) for j in (1, 3, 5))); d.line([X(i * 32) + 2, Y(h), X(i * 32 + 32) - 2, Y(h)], fill=c, width=6)
d.line([(X(i), Y(h)) for i, h in enumerate(w)], fill=INK, width=3)
for i in range(n + 1): d.line([X(i * 128), T - 10, X(i * 128), B + 14], fill=DIM, width=2)
for x, c, t in ((20, SEE, "see-through"), (330, RED, "red"), (500, GREEN, "green"), (710, BLUE, "blue")): d.rectangle([x, 452, x + 32, 484], fill=c); words(d, x + 44, 481, t, INK, 34)
words(d, 20, 560, "2. Each color less the see-through byte: a pixel")
for i in range(n): d.rectangle([X(i * 128) + 3, 580, X(i * 128 + 128) - 3, 680], fill=tuple(int(q) for q in pic[r, k0 + i]), outline=DIM)
words(d, 20, 750, "3. The whole row of 256 pixels, as heard"); put(im, pic[r][None], 20, 770, 960, 70); d.rectangle([20 + k0 * 3.75, 764, 20 + (k0 + n) * 3.75, 846], outline=ORANGE, width=4); keep(im, "wave-to-pixels.png")

# 2. The first icon as the short program draws it, with what disturbs it
im, d = sheet(700); from PIL import Image as I; q = I.open(sys.argv[2]).convert("RGB") if len(sys.argv) > 2 else I.fromarray(pic[:, ::-1].astype(np.uint8)); H = 560; im.paste(q.resize((H, H), I.NEAREST), (10, 70)); words(d, 10, 44, "LOCK's sound, 1.2 to 176 s")
for a, z, c, t in ((0, 36, ORANGE, ("Moved sideways", "")), (36, 48, SEE, ("Voice, 0:26 to 0:34", "")), (48, 140, GREEN, ("Clear", "")), (140, 256, BLUE, ("From 1:37 on,", "Doom 3 as well"))):
    y0, y1 = 70 + a * H / 256, 70 + z * H / 256; d.line([586, y0 + 3, 586, y1 - 3], fill=c, width=10); m = (y0 + y1) / 2; y = m + 12 if not t[1] else m - 8
    if a == 36: y = m + 2
    words(d, 612, y, t[0], c, 34); t[1] and words(d, 612, y + 42, t[1], c, 34)
words(d, 10, 680, "Drawn by the program below", DIM, 34); keep(im, "icon-parts.png")

# 3. How much of each program is heard, to scale: 1 million bytes = 80 pixels
im, d = sheet(560); s = 960 / 11.64e6
for y, name, N, a, z, c, t in ((60, "Hearthstone.exe, 11.63 million bytes", 11631664, 8769341, 11236674, ORANGE, "2.47 million"), (270, "DOOM3.exe, 5.84 million bytes", 5836800, 3426231, 5836800, BLUE, "2.41 million")):
    words(d, 20, y - 12, name); d.rectangle([20, y + 8, 20 + N * s, y + 78], fill="#333333"); d.rectangle([20 + a * s, y + 8, 20 + z * s, y + 78], fill=c); d.text((20 + (a + z) / 2 * s, y + 43), "heard", font=font(34), fill=BG, anchor="mm"); arrow(d, 20 + z * s, y + 108, 20 + a * s + 30, y + 108, c); words(d, 20 + a * s - 14, y + 120, t, c, 34, "rs")
words(d, 20, 470, "Gray: not in the video. The first byte is at the left.", DIM, 34); words(d, 20, 520, "The arrows show the direction of playing: backward.", DIM, 34); keep(im, "share.png")

# 4. How GSM holds a block (a drawing, not measured)
im, d = sheet(600); words(d, 20, 42, "The file, in pieces of 33 bytes"); ok = {0: ORANGE, 3: GREEN, 7: BLUE}; W = 96; cur = None
for i in range(10):
    x = 20 + i * W; c = ok.get(i); cur = c or cur; d.rectangle([x, 62, x + W - 8, 142], fill=c or "#333333"); d.text((x + W / 2 - 4, 102), "1101" if c else "no", font=font(32), fill=BG if c else DIM, anchor="mm"); arrow(d, x + W / 2 - 4, 156, x + W / 2 - 4, 204, DIM, 4)
    d.rectangle([x, 290, x + W - 8, 390], outline=GREY); f = {ORANGE: lambda t: np.sin(6.3 * t) * np.exp(-2 * t), GREEN: lambda t: -np.exp(-((t - .3) / .07) ** 2) + .5 * np.exp(-((t - .6) / .1) ** 2), BLUE: lambda t: np.sin(19 * t) * t}[cur]; t = np.linspace(0, 1, 60); d.line([(x + 4 + q * (W - 16), 340 - 40 * f(q)) for q in t], fill=cur, width=5)
words(d, 20, 270, "The sound, in blocks of 160 samples")
for y, t in ((450, "Colored: a piece that begins with the bits 1101 is"), (492, "valid, and gives a new block."), (546, "Gray: not valid. The last valid block is heard again.")): words(d, 20, y, t, DIM, 34)
keep(im, "gsm-hold.png")

# clips, made quieter
v = glob.glob("one-offs/first-channel/*LOCK-P5*")[0]
for n, t, s, side, g in (("voice", 24, 12, "pan=stereo|c0=c0|c1=c1", -10), ("left", 929, 10, "pan=mono|c0=c0", -9), ("right", 1044, 15, "pan=mono|c0=c1", -18)):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", v, "-t", str(s), "-map", "0:a:0", "-af", f"{side},volume={g}dB,afade=t=in:d=0.05,afade=t=out:st={s - .1}:d=0.1", "-b:a", "128k", f"{OUT}{n}.mp3"], check=True)
