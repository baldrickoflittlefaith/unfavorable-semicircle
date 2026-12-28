"""The figures of the page on LOCK's soundtrack that need no program file, measured again with code of its own. Run from the project's top folder:
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  nice python3 -B analysis/lock-sound-page/walk/measure.py LOCK.f32 > analysis/lock-sound-page/walk/measure.txt"""
import sys, numpy as np
from PIL import Image
R = 48000; S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2); cor = lambda a, b: float(np.corrcoef(np.ravel(a), np.ravel(b))[0, 1])
ch = lambda a, n, c: np.asarray(S[int(a):int(a) + int(n), c], float); print("length", round(len(S) / R, 2), "s")
b = ch(58480, 256 * 256 * 128, 0).reshape(256, 256, 4, 32).mean(3); col = (b[..., 1:] - b[..., :1])[:, ::-1]
icon = np.asarray(Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGB").resize((256, 256), 1), float)
print("ICON, rows 70 to 144, red, green, blue against the iPhone icon:", [round(cor(col[70:145, :, k], icon[70:145, :, k]), 2) for k in range(3)])
wrong = [cor(np.roll(col[70:145], s, 1), icon[r:r + 75]) for r in range(0, 181, 12) for s in range(0, 256, 16) if abs(r - 70) > 20]
print("  all three colours together:", round(cor(col[70:145], icon[70:145]), 2), "| best of", len(wrong), "wrong places:", round(max(wrong), 2))
print("  see-through value is the highest of its four in rows 70 to 144:", f"{(b[70:145].argmax(2) == 0).mean():.0%}")
top = [(cor(np.roll(col[8:36], s, 1), icon[8:36]), s) for s in range(-128, 128)]; print("  rows 8 to 35, above the voice: best when moved sideways by", max(top)[1], "pixels, likeness", round(max(top)[0], 2), "; not moved", round(cor(col[8:36], icon[8:36]), 2))
print("VOICE, likeness of left and right in half seconds:", [(t / 2, round(cor(ch(t * R / 2, R / 2, 0), ch(t * R / 2, R / 2, 1)), 2)) for t in range(50, 74)])
print("  median of 3,000 later half seconds:", round(float(np.median([abs(cor(ch(t * R / 2, R / 2, 0), ch(t * R / 2, R / 2, 1))) for t in range(80, 3080)])), 3))
print("RIGHT"); m = 11815
for a in (12, 52, 112, 182, 352, 642, 912, 1192, 1392, 1522):
    y = ch(a * R, 12 * R, 1); print(f"  {a} s: one repeat on {max(cor(y[:m], y[d:d + m]) for d in (m, m + 1)):.3f}; 40 repeats on {max(cor(y[:m], y[d:d + m]) for d in range(472614, 472619)):.3f}")
y = np.zeros(R)
for a in range(60, 1640, 20): y += abs(np.fft.fft(ch(a * R, R, 1) * np.hanning(R))) ** 2
db = lambda a, z: 10 * np.log10(y[a:z].mean()); print("  strength against 280 to 300 Hz, dB:", {a: round(db(a, a + 10) - db(280, 300), 1) for a in (300, 310, 320, 330, 340)}); print("  160 samples in one repeat are", round(160 / (11815.4 / R), 2), "a second")
u, v = col[70:145], icon[70:145]; print("ICON, the three colours together after each has its own average taken off:", round(cor(u - u.mean((0, 1)), v - v.mean((0, 1))), 2), "| average of red, green, blue in the sound:", (u.mean((0, 1)) / u.std()).round(2).tolist(), "in the icon:", (v.mean((0, 1)) / v.std()).round(2).tolist())
