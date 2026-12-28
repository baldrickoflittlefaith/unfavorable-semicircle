"""The drawings and short sounds of NODE's page.   nice PYTHON -B analysis/node-page/figures.py     (project folder; numpy, scipy, matplotlib, PIL, ffmpeg)"""
import subprocess, sys
import numpy as np
sys.path[:0] = ["analysis/shorter-pages"]
import kit; from kit import *; kit.O = O = "analysis/node-page/"
F = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Third YouTube/♐NODE.mp4"; r = 44100
c = np.fromfile("viewer/composites/one-offs/node.rgb", np.uint8).reshape(-1, 3); P = c[np.arange(len(c)) % 6 != 4].reshape(299, 699, 3)
# 1. the parts of the picture, on a smoothed copy
z = 1000 / 699; h = int(299 * z); im, d = sheet(h); put(im, mean(P, 1.6), 0, 0, 1000, h, True)
for n, (r0, r1, c0, c1), at in ((1, (0, 4, 0, 36), (76, 19)), (2, (15, 58, 9, 52), (76, 56)), (3, (0, 104, 172, 270), (221, 52)), (4, (105, 193, 514, 583), (548, 150)), (5, (193, 261, 498, 584), (541, 228)), (6, (261, 299, 0, 699), (350, 280))):
    d.rectangle([c0 * z, r0 * z, c1 * z - 1, min(r1 * z, h) - 1], outline="#ffffff", width=4); x, y = at[0] * z, at[1] * z; d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=BG, outline="#ffffff", width=3); d.text((x, y), str(n), font=font(36), fill=INK, anchor="mm")
save(im, "parts.png")
# 2. the marks
q = 25; im, d = sheet(330); x0, y0 = 12, 74; put(im, P[:6, :39], x0, y0, 39 * q, 6 * q)
for k in range(4):
    X = x0 + (9 * k + 4) * q; words(d, X, 52, "help"[k], INK, 42, "ms"); words(d, X, 276, "song"[k], INK, 42, "ms"); d.line([x0 + 9 * k * q + 4, 62, x0 + (9 * k + 8) * q - 4, 62], fill=ORANGE, width=4); d.line([x0 + 9 * k * q + 4, 236, x0 + (9 * k + 8) * q - 4, 236], fill=ORANGE, width=4)
words(d, 12, 318, "letters of row 1 above, of row 4 below", DIM, 34); save(im, "marks.png")
# 3. the two striped rectangles, same scale
H = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3)[:, np.arange(750) % 15 != 8]; s = 3.2; im, d = sheet(475); w = int(152 * s)
put(im, P[2:112, 0:152], 14, 70, w, int(110 * s)); put(im, H[32:142, 25:177], 26 + w, 70, w, int(110 * s)); words(d, 14, 50, "NODE", n=36); words(d, 26 + w, 50, "HARVEST", n=36); words(d, 14, 463, "Each part: 152 × 110 pixels of the picture", DIM, 34); save(im, "rectangles.png")
# 4. sounds
def snd(s, t): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(s), "-i", F, "-t", str(t), "-map", "0:a:0", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16) / 32768
for n, s, t in (("squeal-8-04", 483.7, 3.2), ("squeal-20-40", 1240.3, 3.2), ("high-noise", 1407.6, 1.2), ("crunching", 3528.8, 33.6), ("melody", 8219.2, 11.6)): subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", str(s), "-i", F, "-t", str(t), "-map", "0:a:0", "-af", "volume=" + ("2" if n == "melody" else "1" if n == "crunching" else "0.5"), "-map_metadata", "-1", "-b:a", "128k", O + n + ".mp3"], check=True)
im, d = sheet(300); X = lambda s: 30 + s / 8360 * 940; d.line([30, 150, 970, 150], fill="#666", width=6)
for s, e, t, y in ((483.8, 486.8, "1", 96), (1240.4, 1243.4, "2", 96), (1407.8, 1408.7, "3", 96), (3528.9, 3562.2, "4", 96), (8219.4, 8230.6, "5", 96)): d.rectangle([X(s) - 4, 112, max(X(e), X(s)) + 4, 188], fill=ORANGE); words(d, X(s) + {"2": -9, "3": 9}.get(t, 0), y, t, ORANGE, 38, "ms")
for hh in (0, 1, 2): X0 = X(hh * 3600); d.line([X0, 192, X0, 214], fill=DIM, width=3); words(d, X0, 252, f"{hh}:00", DIM, 34, "ms" if hh else "ls")
words(d, 500, 292, "hours; bars drawn wider than true", DIM, 34, "ms"); save(im, "timeline.png")
# 5. the two squeals: the same 8 milliseconds, lined up
a, b = snd(483.8, 3.0), snd(1240.4, 3.0); f = np.fft.irfft(np.conj(np.fft.rfft(a, 2 ** 19)) * np.fft.rfft(b, 2 ** 19)); o = int(f.argmax()); o -= 2 ** 19 * (o > 2 ** 18); i = r; n = r * 8 // 1000; u, v = a[i:i + n], b[i + o:i + o + n]; print("shift", o / r, "likeness of this part", np.corrcoef(u, v)[0, 1])
m = max(np.abs(u).max(), np.abs(v).max()); im, d = sheet(520)
for w_, y, col, t in ((u, 150, ORANGE, "8:04"), (v, 370, BLUE, "20:40")): d.line([(30 + k / n * 940, y - w_[k] / m * 95) for k in range(n)], fill=col, width=4, joint="curve"); words(d, 30, y - 100 + (0 if y < 200 else 0), t, col, 36)
words(d, 500, 510, "8 thousandths of a second, one second into each", DIM, 34, "ms"); save(im, "squeals.png")
# 6. the melody and the score
m = snd(8219.37, 6.4); W = 8192; T = np.arange(0, int(6.0 * r) - 0, r // 100); lo, hi = np.log2(150), np.log2(800); hh = 560; ys = 2 ** np.linspace(hi, lo, hh); G = []
for t in T: x = m[t:t + W]; x = np.pad(x, (0, W - len(x))); A = np.abs(np.fft.rfft(x * np.hanning(W), 4 * W)); G.append(np.interp(ys, np.fft.rfftfreq(4 * W, 1 / r), 20 * np.log10(A + 1e-6)))
G = np.array(G).T; v = np.clip((G - G.max() + 38) / 38, 0, 1); rgb = np.stack([12 + v * 230] * 3, 2); im, d = sheet(760); put(im, rgb, 40, 90, 940, hh, True); words(d, 40, 50, "alexander's notes, and the tones measured", n=36)
S = "C F A D C B A G E C E F E D E F".split(); M = [60, 53, 57, 62, 60, 59, 57, 55, 52, 60, 64, 65, 64, 62, 64, 65]
for k, (nm, n_) in enumerate(zip(S, M)):
    x0 = 40 + k * .375 / 6 * 940; x1 = x0 + .375 / 6 * 940 - 5; words(d, (x0 + x1) / 2, 700, nm, ORANGE, 36, "ms")
    for oc in (0, 12, 24):
        fr = 430.3 * 2 ** ((n_ + oc - 69) / 12)
        if 150 < fr < 800: y = 90 + (hi - np.log2(fr)) / (hi - lo) * hh; d.line([x0 + 3, y - 13, x1, y - 13], fill=ORANGE, width=4); d.line([x0 + 3, y + 13, x1, y + 13], fill=ORANGE, width=4)
words(d, 500, 746, "first 6 seconds; 150 Hz at the bottom, 800 at the top", DIM, 34, "ms"); save(im, "melody.png")
