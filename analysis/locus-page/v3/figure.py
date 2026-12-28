"""Draws example.png and makes the two short sounds of the worked example. Run from the project folder, after example.py:
   nice python3 -B analysis/locus-page/v3/figure.py "LOCUS 9.webm"
The wave is that of the video, with loudness fitted and the lost tone near 180 Hz put back: its strength is the slow curve that example.py fits to the characters. The heights between the characters are not used in the fit. They come out near the values that the noise can have (printed: compare word.txt, -20.5 and 3.3). Rings are calculated from the bytes of the file, dots are read from the sound."""
import os, subprocess, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/../../shorter-pages"]
from example import START, RATE, FINE, heights, places, curve; from kit import font, sheet, words, ring, INK, DIM, ORANGE, BLUE, GREEN
def cut(start, seconds, rate): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(seconds), "-i", sys.argv[1], "-map", "0:a:0", "-af", f"pan=mono|c0=c0,aresample={rate}:filter_size=128:cutoff=0.99", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
TEXT = b"d:\\cef-20160616\\chromium\\src\\"; N = 15; x = cut(START, 10, RATE * FINE) * 128
p = max(range(FINE), key=lambda p: ((x[p::FINE] - x[p::FINE].mean()) ** 4).mean() / x[p::FINE].var() ** 2); s = x[p::FINE]; h = heights(TEXT); i = int(places(s, h).argmax()); a = p + i * FINE
got = s[i:i + 57:2]; Q = curve(29); z = h - Q @ (Q.T @ h); g = got - Q @ (Q.T @ got); k = (g @ z) / (g @ g)
t = np.linspace(-1, 1, 29); poly = np.polyfit(t, h - k * got, 3); where = lambda u: (u / FINE / 2) / 14 - 1      # u: fine steps after the first height
u = np.arange(-FINE, (2 * N) * FINE); wave = k * x[a + u] + np.polyval(poly, where(u)) * np.cos(np.pi * u / FINE)
im, d = sheet(800); X = lambda c: 135 + 58.5 * c; Y = lambda v: 390 - 2.05 * v
words(d, 18, 50, "A twelfth of a second of LOCUS 9, at 2:03:26", INK, 36)
for m, w, c, r in ((18, "The sound", BLUE, 0), (260, "Height read", BLUE, 1), (510, "Calculated from the file", ORANGE, 2)):
    if r == 1: d.ellipse([m, 84, m + 20, 104], fill=c)
    if r == 2: ring(d, m + 14, 94, 14, c, 5)
    if r == 0: d.line([m, 94, m + 34, 94], fill=DIM, width=4)
    words(d, m + (44 if r == 0 else 40), 106, w, DIM, 34)
for v in (0, 50, 100): d.line([110, Y(v), 990, Y(v)], fill="#333333", width=2); d.text((100, Y(v)), str(v), font=font(34), fill=DIM, anchor="rm")
d.line([(X(q / FINE / 2), Y(v)) for q, v in zip(u, wave)], fill="#8a8a88", width=3)
for c in range(N):
    v = wave[FINE + 2 * c * FINE]; ring(d, X(c), Y(h[c]), 15, ORANGE, 5); d.ellipse([X(c) - 7, Y(v) - 7, X(c) + 7, Y(v) + 7], fill=BLUE); d.line([X(c), 535, X(c), 555], fill="#555555", width=2)
    d.text((X(c), 650), chr(TEXT[c]), font=font(48), fill=GREEN, anchor="ms"); d.text((X(c), 750), str(TEXT[c]), font=font(30 if TEXT[c] > 99 else 34), fill=INK, anchor="ms")
words(d, 18, 595, "The file libcef.dll: character", DIM, 34); words(d, 18, 705, "and byte", DIM, 34); im.save(H + "/example.png", optimize=True)
print("heights just before the characters, which belong to the noise:", [round(float(wave[2 * c * FINE]), 1) for c in range(N)])
SR = 44100; full = cut(START, 10, SR); b = int(round(a / (RATE * FINE) * SR)); n = int(round(58 / RATE * SR)); one = full[b:b + n]; gap = np.zeros(SR // 2); fast = one[::8]
def write(y, name, note): y = y / np.abs(y).max() * .7; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", H + "/" + name], input=y.astype("<f4").tobytes(), check=True); print(name, note, f"{len(y) / SR:.2f} s")
m = int(4 * SR); print(f"text begins {START + b / SR:.3f} s, lasts {n / SR:.3f} s; it is {(b - (b - m)) / SR:.2f} s after the start of around.mp3")
write(full[b - m:b + n + 4 * SR - 1], "around.mp3", "normal speed"); write(np.r_[np.tile(one, 12), gap, np.tile(fast, 60)], "path-repeated.mp3", "the 29 characters 12 times, half a second of silence, then 60 times at eight times the speed")
