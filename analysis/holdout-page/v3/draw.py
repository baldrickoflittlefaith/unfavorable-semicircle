"""Two drawings for the page of HOLDOUT. Run from the project folder:
    python3 -B analysis/holdout-page/v3/draw.py
one-letter.png  piece 734 beside piece 61, and its likeness to the first example of each of the 34 noises
two-copies.png  HOLDOUT and RESET STRANGE YD at 0:10, as they stand in the files and with the delay removed
Everything is measured here from the two videos; the figures are printed."""
import subprocess, sys
import numpy as np
sys.path.insert(0, "analysis/shorter-pages"); sys.path.insert(0, "tools")
from kit import *
OUT = "analysis/holdout-page/v3/"
A, B = "one-offs/second-channel/HOLDOUT.webm", "one-offs/second-channel/RESET_STRANGE_YD-234123114.mp4"
def sound(f, rate, seconds):
    return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vn", "-t", str(seconds), "-ar", str(rate), "-f", "f32le", "-"],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE).stdout, "<f4").astype(float)
# the first piece of each noise, as the page's key and its ten phrases give them
KEY = "By the swing of the square manthe tide of the seawaterseeps beneath the hidden rockIn the murkiness "
first = {}
for i, c in enumerate(KEY): first.setdefault(c, i + 1)
first.update(dict(l=116, v=128, V=130, A=194, T=234, z=289, W=317, S=351, H=458, F=808))
def likeness(s, rate, n, m, shift):                    # best over shifts of piece n along piece m; middle 0.9 s
    L, at = int(.9 * rate), lambda k: round((k - 1) * 44106.129 / 44100 * rate + .05 * rate)
    a = s[at(m):at(m) + L]; a = a - a.mean(); best = (-1, 0)
    for d in range(-shift, shift + 1):
        b = s[at(n) + d:at(n) + d + L]; b = b - b.mean(); best = max(best, (a @ b / np.sqrt((a @ a) * (b @ b)), d))
    return best

s = sound(A, 11025, 830); like = {c: likeness(s, 11025, 734, m, 20)[0] for c, m in first.items()}
order = sorted(first, key=lambda c: (c == " ", c.isupper(), c))
print("likeness of piece 734 to each noise:", {c: round(float(like[c]), 3) for c in sorted(like, key=like.get, reverse=True)})
t = sound(A, 44100, 740); d = likeness(t, 44100, 734, 61, 80); print("at 44,100 samples a second:", round(float(d[0]), 3), "moved by", d[1])
at = lambda k, e: round((k - 1) * 44106.129 + .4 * 44100) + e
im, dr = sheet(1020)
def wave(x, y0, colour, w, n, amp=75):
    dr.line([(20 + i * 960 / (n - 1), y0 - amp * v) for i, v in enumerate(x)], fill=colour, width=w, joint="curve")
n = 353
words(dr, 20, 44, "Piece 734, the unknown noise"); wave(t[at(734, d[1]):at(734, d[1]) + n], 150, INK, 5, n)
words(dr, 20, 290, "Piece 61, the b of \"beneath\"", ORANGE); wave(t[at(61, 0):at(61, 0) + n], 396, ORANGE, 5, n)
words(dr, 20, 540, "Likeness of piece 734 to each of the 34 noises")
base, top = 880, 580
for v in (0, .5, 1):
    y = base - v * (base - top); dr.line([70, y, 990, y], fill="#3a3a3a", width=2); words(dr, 58, y + 12, {0: "0", .5: "0.5", 1: "1"}[v], DIM, 32, "rs") if v != .5 else None
for i, c in enumerate(order):
    x = 76 + i * 27; h = max(like[c], 0) * (base - top)
    dr.rectangle([x, base - h, x + 19, base], fill=ORANGE if c == "b" else BLUE)
    if c == " ": dr.text((994, base + 122), "space", font=font(34), fill=INK, anchor="rs")
    else: dr.text((x + 10, base + (40 if i % 2 == 0 else 84)), c, font=font(34), fill=ORANGE if c == "b" else INK, anchor="ms")
im.save(OUT + "one-letter.png", optimize=True)

R = 48000; a, b = sound(A, R, 31), sound(B, R, 31); k0 = 3483; q = a[10 * R:30 * R]; best = max(((q - q.mean()) @ (z - z.mean()) / np.sqrt(((q - q.mean()) @ (q - q.mean())) * ((z - z.mean()) @ (z - z.mean()))), k)
    for k in range(k0 - 20, k0 + 21) for z in [b[10 * R + k:30 * R + k]]); z = b[10 * R + best[1]:30 * R + best[1]]; g = q.std() / z.std()
print(f"copies at 0:10: likeness {best[0]:.4f}, delay {best[1]} samples of 48,000 = {best[1] / 48:.2f} ms, HOLDOUT {g:.3f} times as loud")
im, dr = sheet(760); n = 385; p = 10 * R + 24000
words(dr, 20, 44, "At the same time in both files")
wave(a[p:p + n], 200, ORANGE, 10, n, 100); wave(b[p:p + n], 200, INK, 4, n, 100)
words(dr, 20, 390, "RESET STRANGE YD 72.6 ms later")
wave(a[p:p + n], 546, ORANGE, 10, n, 100); wave(b[p + best[1]:p + best[1] + n], 546, INK, 4, n, 100)
words(dr, 20, 730, "Orange: HOLDOUT. White: RESET STRANGE YD", DIM)
im.save(OUT + "two-copies.png", optimize=True)
