"""The drawings, the turnable model and the sounds of the SLIM page.   nice PYTHON -B analysis/slim-page/figures.py     (from the project folder, after rounds.py)"""
import glob, subprocess, sys
import numpy as np
sys.path[:0] = ["analysis/shorter-pages", "tools"]
import kit; from kit import *; kit.O = O = "analysis/slim-page/"
import model
F = [glob.glob(f"archive-org/unfavorablesemicircle_201912/youtube2/*SLIM {i}-*.webm")[0] for i in range(4)]; ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", *a], capture_output=True, check=True).stdout
raw = lambda i: np.fromfile(f"viewer/composites/series/slim-{i}.rgb", np.uint8).reshape(-1, 3).astype(float)
R = [raw(i) for i in range(4)]; S = np.concatenate([r[:21600] for r in R]); P = 14130; COL = ["#ff8a3d", "#5aa9ff", "#4fd39b", "#c98bff", "#e8d44d"]
# 1. eight frames
px = np.frombuffer(ff("-i", F[0], "-frames:v", "8", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"), np.uint8).reshape(-1, 50, 50, 3); im, d = sheet(610)
for k in range(8): x, y = 14 + (k % 4) * 246, 12 + (k // 4) * 300; put(im, px[k], x, y, 234, 234); words(d, x + 117, y + 278, f"frame {k}", DIM, 34, "ms")
save(im, "frames.png")
# 2. the rounds and the scan
im, d = sheet(900); X = lambda f: 30 + f / 86400 * 940; words(d, 30, 50, "The four videos, joined in order", n=36)
for i in range(4): d.rectangle([X(21600 * i) + 2, 72, X(21600 * (i + 1)) - 2, 142], fill="#3a3a38"); d.text((X(21600 * i + 10800), 108), f"SLIM {i}", font=font(36), fill=INK, anchor="mm")
words(d, 30, 212, "The rounds of the list", n=36)
for k in range(7): a, b = X(k * P), X(min((k + 1) * P, 86400)); d.rectangle([a + 2, 234, b - 2, 304], fill=COL[k % 5]); d.text(((a + b) / 2, 270), str(k + 1), font=font(38 if k < 6 else 28), fill="#0c0c0c", anchor="mm")
words(d, 30, 354, "Same color: same positions. Rounds 6, 7: turned", DIM, 34)
s = np.load(O + "scan.npy"); words(d, 30, 460, "Agreement, by distance in the list", n=36); y0, h = 800, 300; d.line([30, y0, 970, y0], fill="#666", width=2)
c = X(np.arange(len(s)) + 1000).astype(int); top = np.zeros(1000); np.maximum.at(top, c, s)
for x in range(30, 970): d.line([x, y0, x, y0 - max(top[x], 0) / 70 * h], fill=INK, width=1)
for k in range(1, 7): x = X(k * P); d.line([x, y0 - max(s[k * P - 1000], 0) / 70 * h, x, y0], fill=ORANGE, width=6); words(d, x, y0 + 42, str(k), ORANGE, 36, "ms")
words(d, 500, 888, "distance, in rounds of 14,130 frames", DIM, 34, "ms"); save(im, "rounds.png")
# 3. the clouds, one fixed view
a, b = S[:15750], S[5 * P:5 * P + 15750]; u, _, vt = np.linalg.svd((b - b.mean(0)).T @ (a - a.mean(0))); mid = S[:P].mean(0); back = lambda x: (x - b.mean(0)) @ (u @ vt) + a.mean(0)
w, V = np.linalg.eigh(np.cov(((a + back(b)) / 2).T)); V = V[:, ::-1]; Q = [S[k * P:(k + 1) * P] for k in range(6)]
def view(x, c, n=460):
    p = (x - mid) @ V[:, :2] * 3.1; p[:, 1] *= -1; im = np.zeros((n, n)); q = (p + n / 2).round().astype(int); q = q[((q > 1) & (q < n - 2)).all(1)]
    for i in (0, 1):
        for j in (0, 1): np.add.at(im, (q[:, 1] + i, q[:, 0] + j), 1)
    v = np.minimum(im / 3, 1)[..., None]; v = np.where(v > 0, .35 + .65 * v, 0); return 12 * (1 - v) + v * np.array([int(c[k:k + 2], 16) for k in (1, 3, 5)])
im, d = sheet(1660)
for k, (t, x, c) in enumerate((("Round 1: SLIM 0", Q[0], COL[0]), ("Round 2: SLIM 0, 1", Q[1], COL[1]), ("Round 3: SLIM 1", Q[2], COL[2]), ("Round 4: SLIM 1, 2", Q[3], COL[3]), ("Round 6: SLIM 3, posted", Q[5], "#f3f3f1"), ("Round 6, turned back", back(Q[5]), COL[0]))): x0, y0 = 20 + (k % 2) * 490, 60 + (k // 2) * 545; put(im, view(x, c), x0, y0, 460, 460); d.rectangle([x0, y0, x0 + 460, y0 + 460], outline="#333"); words(d, x0 + 4, y0 - 14, t, n=36)
save(im, "clouds.png")
im, d = sheet(560)
for k, (t, x) in enumerate((("Round 1 alone", a), ("Rounds 1 and 6, averaged", (a + back(b)) / 2))): x0 = 20 + k * 490; put(im, view(x, COL[0]), x0, 70, 460, 460); d.rectangle([x0, 70, x0 + 460, 530], outline="#333"); words(d, x0 + 4, 54, t, n=36)
save(im, "average.png")
parts = {"Round 1 (SLIM 0)": (Q[0], COL[0], 0), "Round 2 (SLIM 0 and 1)": (Q[1], COL[1], 1), "Round 3 (SLIM 1)": (Q[2], COL[2], 1), "Round 4 (SLIM 1 and 2)": (Q[3], COL[3], 1), "Round 5 (SLIM 2 and 3)": (Q[4], COL[4], 1), "Round 6 (SLIM 3), as posted": (Q[5], "#f3f3f1", 0), "Round 6, turned back": (back(Q[5]), "#a5a5a2", 1)}
model.save(O + "slim-rounds.model.json", "SLIM, round by round", [model.points(n, x[::2].clip(0, 255), c, hidden=bool(h)) for n, (x, c, h) in parts.items()])
# 4. sound
x = np.frombuffer(ff("-i", F[0], "-map", "0:a:0", "-f", "f32le", "-"), "<f4").reshape(-1, 2); sr = 44100
im, d = sheet(1000)
def wave(ch, t0, sec, y, h, c):
    z = x[int(t0 * sr):int((t0 + sec) * sr), ch]; n = len(z) // 940; z = z[:n * 940].reshape(940, n); [d.line([30 + k, y - z[k].max() * h, 30 + k, y - z[k].min() * h + 1], fill=c, width=1) for k in range(940)]
words(d, 30, 46, "Left side, 6 seconds from 1:00", n=36); wave(0, 60, 6, 190, 120, "#8a8a86")
for k in range(4): X0 = 30 + 940 * 1.9 * k / 6; d.line([X0, 66, X0, 314], fill=ORANGE, width=4)
words(d, 30, 358, "Orange: every 1.9 seconds, the same sound again", ORANGE, 34)
T0 = 11.8; words(d, 30, 440, "Right side, 1.5 seconds from 0:11.8", n=36); wave(1, T0, 1.5, 660, 140, BLUE)
for p, q, t in ((0, .56, "steady tone"), (.6, 1.02, "busy"), (1.06, 1.5, "slow rise")): X0, X1 = 30 + p / 1.5 * 940, 30 + q / 1.5 * 940; d.line([X0, 830, X1, 830], fill=ORANGE, width=5); words(d, (X0 + X1) / 2, 878, t, ORANGE, 36, "ms")
im = im.crop((0, 0, 1000, 900)); save(im, "sound.png")
# 5. the steady tone against the two codes (their middle and size come from analysis/slim-right/lead_check.py, which fed FF 7F to FFmpeg's decoders)
y = x[int(5 * sr):int(5 * sr) + sr // 4, 1] * 128.; t = np.arange(len(y)) / sr; f0 = 71.25; ph = np.angle((y * np.exp(-2j * np.pi * f0 * t)).sum()); n = int(3 / f0 * sr); t0 = int((1 - (ph / 2 / np.pi + .5) % 1) / f0 * sr); y = y[t0:t0 + n]; tt = np.arange(n) / sr * f0
im, d = sheet(760); Y = lambda v: 390 - v * 2.3; xs = 30 + tt / 3 * 940; q = np.angle((y * np.exp(-2j * np.pi * tt)).sum())
for m, a, c, wd in ((-68., 120., ORANGE, 5), (-82.53, 90.94, BLUE, 16)): v = np.maximum(m + a * np.cos(2 * np.pi * tt + q), -128); d.line(list(zip(xs, Y(v))), fill=c, width=wd, joint="curve"); print("tone, miss against middle", m, "size", a, ":", round(float(np.sqrt(((v - y) ** 2).mean())), 2), "units")
d.line(list(zip(xs, Y(y))), fill="#ffffff", width=4); words(d, 30, 60, "Three turns of the tone (0.042 seconds)", n=36)
words(d, 30, 128, "Orange: IMA, calculated", ORANGE, 36); words(d, 30, 180, "Blue: VOX, calculated", BLUE, 36); words(d, 30, 232, "White: SLIM 0, right side", n=36); im = im.crop((0, 0, 1000, 720)); save(im, "tone.png")
# 6. short sounds
for n, i, c, a, l in (("left-slim-0", 0, 0, 60, 8), ("left-slim-1", 1, 0, 60, 12), ("right-slim-0", 0, 1, 4, 12)): ff("-y", "-ss", str(a), "-t", str(l), "-i", F[i], "-af", f"pan=mono|c0=c{c},volume=0.5", "-map_metadata", "-1", "-b:a", "128k", O + n + ".mp3")
for i in (0, 1):   # 71.25 numbers a second made 8,000
    r = ff("-i", F[i], "-af", "pan=mono|c0=c1", "-ar", "3000", "-f", "s16le", "-"); open(O + "t.raw", "wb").write(r); ff("-y", "-f", "s16le", "-ar", str(round(3000 * 8000 / 71.25)), "-ac", "1", "-i", O + "t.raw", "-af", "aresample=44100,highpass=f=40,volume=0.5", "-map_metadata", "-1", "-b:a", "128k", O + f"right-slim-{i}-at-8000.mp3")
import os; os.remove(O + "t.raw")
