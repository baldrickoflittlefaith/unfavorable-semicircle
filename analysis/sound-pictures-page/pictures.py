"""Draws the pictures in LOCK's left channel from our copy of the video, one pixel for each buzz of the sound, and checks the second icon.
Nothing is cleaned. Each picture is slid sideways so that it isn't cut in two, and its greys are stretched to its own range.
Run from the project's top folder, with LOCK's sound as raw floats, and any Python that has numpy and matplotlib:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  python3 -B analysis/sound-pictures-page/pictures.py LOCK.f32 > analysis/sound-pictures-page/pictures.txt"""
import numpy as np, sys, glob, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
R = 48000; OUT = "analysis/sound-pictures-page/"; DOCS = "sources/community-wiki/docs/"
x = np.fromfile(sys.argv[1], "<f4").reshape(-1, 2)[:, 0].astype(float); total = np.r_[0, np.cumsum(x)]; at = np.arange(len(total))

# 1. Row length and buzz, measured separately
def row(a, b, guess):
    y = x[int(a * R):int(b * R)]; i = np.arange(len(y)); return max((np.corrcoef(np.interp(t, i, y), np.interp(t + P, i, y))[0, 1], P) for P in np.arange(guess - 30, guess + 31.) for t in [np.arange(0, len(y) - P - 2, 7.)])
def buzz(a, b):
    y = x[int(a * R):int(b * R)]; F = abs(np.fft.rfft(y * np.hanning(len(y)), 1 << 22)); f = np.fft.rfftfreq(1 << 22, 1 / R); m = (f > 340) & (f < 520); return f[m][F[m].argmax()]
print("picture, stretch measured in seconds, samples in a row, likeness of neighbouring rows (1 is identical), buzzes a second, buzzes in a row")
for name, a, b, g in (("first icon", 35, 95, 32768), ("second icon", 180, 270, 24576), ("cube", 385, 435, 18700), ("ball", 455, 518, 19880), ("pentagram 4:30, largest", 274.6, 280.3, 6280),
                      ("pentagram 4:30, middle", 271.5, 274, 4180), ("pentagram 5:17, largest", 321.8, 327.5, 6280), ("pentagram 5:17, middle", 318.5, 321, 4180), ("gradient", 1522, 1547, 14640)):
    r, P = row(a, b, g); h = buzz(a, b); print(f"{name:26s}{a}-{b:<8}{P:.0f}  {r:.2f}  {h:.1f}  {P * h / R:.2f}")

# The buzz makes any whole number of peaks look alike, so for the first icon compare the heights of the peaks alone, at every width
h = x[64:]; h = h[:len(h) // 128 * 128].reshape(-1, 128).max(1)[35 * 375:95 * 375]
c = {w: np.corrcoef(h[:-w], h[w:])[0, 1] for w in range(60, 400)}; far = [v for w, v in c.items() if abs(w - 256) > 10]
print(f"first icon, heights of the peaks: likeness at 256 pixels {c[256]:.2f}, at 255 {c[255]:.2f}, at 250 {c[250]:.2f}; best width {max(c, key=c.get)}; more than 10 away, middle {np.median(far):.2f}, highest {max(far):.2f}")

# 2. Is the second icon the same as the first?  Peaks of every 128 samples, 192 to a row, against the icon shrunk to 192, in every position.
step = lambda p: np.diff(p, axis=1, append=p[:, :1])
def z(p): p = p - p.mean(); return p / np.sqrt((p ** 2).sum())
pk = x[64:]; pk = pk[:len(pk) // 128 * 128].reshape(-1, 128).max(1); first = 176 * 375; rows = pk[first:first + 96 * 375 // 192 * 192].reshape(-1, 192)
def best(piece, pic, W):
    t = np.fft.rfft(z(piece), axis=1).conj(); s = step(pic); H = len(piece)
    return max((float(abs(v[q])), y, q, float(v[q])) for y in range(W - H + 1) for v in [np.fft.irfft((np.fft.rfft(z(s[y:y + H]), axis=1) * t).sum(0), W)] for q in [int(abs(v).argmax())])
def grey(f): return np.asarray(Image.open(f).convert("RGB").resize((192, 192), Image.LANCZOS)).astype(float)[..., 0]
ways = {"as it is": lambda p: p, "mirrored": lambda p: p[:, ::-1], "upside down": lambda p: p[::-1], "half turn": lambda p: p[::-1, ::-1]}
icon = DOCS + "hearthstone-heroes-warcraft-2015-04-27.png"
others = [f for f in sorted(glob.glob(DOCS + "*.png") + glob.glob(DOCS + "*.jpg")) if not any(w in f.lower() for w in ("hearth", "audio_comp", "lock"))][::4]
for a, b in ((5, 90), (100, 145), (146, 180)):
    p = step(rows[a:b]); m = np.percentile(abs(p), 98); p = p.clip(-m, m); t = [176 + v * .512 for v in (a, b)]
    k = {w: best(p, g(grey(icon)), 192) for w, g in ways.items()}; w = max(k, key=lambda w: k[w][0]); o = max((best(p, g(grey(f)), 192)[0], f.split("/")[-1]) for f in others for g in ways.values())
    print(f"second icon, {t[0]:.0f} to {t[1]:.0f} s: best {w} {k[w][3]:+.3f} at icon row {k[w][1]}, other ways {max(v[0] for q, v in k.items() if q != w):.3f}; best of {len(others)} other pictures {o[0]:.3f} ({o[1]})")

# 3. The drawing
def pic(start, end, samples, wide):
    n = int((end - start) * R // samples); e = start * R + np.arange(n * wide + 1) * samples / wide; return (np.diff(np.interp(e, at, total)) * wide / samples).reshape(n, wide)
def show(ax, p, title, slide, lo=1, hi=99):
    p = np.roll(p, slide, axis=1); l, h = np.percentile(p, [lo, hi]); ax.imshow(p, cmap="gray", vmin=l, vmax=h, interpolation="nearest"); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, loc="left", fontsize=10.5)
fig, ax = plt.subplots(1, 2, figsize=(9, 4.9), dpi=130, facecolor="white")
show(ax[0], pic(374.6, 449.2, 18702, 190), "Cube, 190 pixels wide", 17); show(ax[1], pic(448.2, 532.4, 19879, 202), "Ball, 202 pixels wide", 197)
fig.tight_layout(); fig.savefig(OUT + "cube-and-ball.png"); plt.close(fig)
fig, ax = plt.subplots(1, 3, figsize=(9, 3.4), dpi=130, facecolor="white")
show(ax[0], pic(270.72, 271.62, 2093, 16), "16 pixels wide", 8); show(ax[1], pic(271.45, 274.4, 4185.2, 32), "32 pixels wide", 11); show(ax[2], pic(274.45, 280.95, 6277, 48), "48 pixels wide", 12)
fig.tight_layout(); fig.savefig(OUT + "pentagrams.png")
