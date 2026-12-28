"""Follows six characters of libcef.dll into the sound of LOCUS 9 and draws the steps (one-word.png). Needs only LOCUS 9: the characters stand in the build path, which is read from the sound itself (analysis/locus-values/repeated.txt).
   nice python3 -B analysis/locus-page/v2/word.py VDIR > analysis/locus-page/v2/word.txt
VDIR holds LOCUS9.npy, made with: python -B analysis/locus-values/read.py VDIR "LOCUS 9"
The noise is calculated, not read: 1479098033 before value 0 of the WAV file, Audacity's published rule, from the start of the block of 220,500 values (follow.py). The place was chosen among the copies of the path where the calculation from heard bytes has not gone astray."""
import os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, H + "/../../shorter-pages")
from follow import FIRST, LIB, BLOCK, L, heard, noise, like, piece
from kit import font, sheet, words, ring, arrow, INK, DIM, ORANGE, BLUE, GREEN
PATH = b"d:\\cef-20160616\\chromium\\src\\"; WORD = b"cef-20"; 
f = FIRST[9]; T = np.frombuffer(PATH, "u1"); lock = lambda i: like(L[q[i - 60:i + 90] & 255], lo[i - 60:i + 90]); V = np.load(sys.argv[1] + "/LOCUS9.npy", mmap_mode="r"); found = []; seen = 0
for block in range(1, 21):   # the first 110,000 bytes of each block of 220,500 values
    w = (-(-f // BLOCK) + block - 1) * BLOCK; k = 15 + 2 * (w - f) - 1; n = 220000; xs = []
    for a in range(0, n, 14336): y = V[k + a - 1024:k + a + 15360].astype("f8") * 128; y[1::2] *= -1; xs.append(piece(y)[0][1024:15360])
    x = np.concatenate(xs); lo, hi = x[::2], x[1::2]; b = np.abs(hi[:, None] - L).argmin(1); b = b + (np.abs(lo - 3.5) < 4) & 255; q = noise(b, w)
    miss = np.sqrt(((np.lib.stride_tricks.sliding_window_view(L[b], len(T)) - L[T]) ** 2).mean(1)); at = [int(i) for i in np.flatnonzero(miss < 1) if 60 < i < len(b) - 90]; seen += len(at); found += [(lock(i), -miss[i], block, i) for i in at]
    if found and max(found)[2] == block: best = (max(found), w, k, lo, hi, q)
(z, r, block, i), w, k, lo, hi, q = best; r = -r; AT = w + i - LIB; print(f"copies of the path looked at: {seen}; likeness of calculated and heard low bytes over 0.99 in {sum(t[0] > .99 for t in found)} of them. The one with the highest is used")
print(f"path at byte {AT:,} of the library, value {AT + LIB:,} of the WAV file, {(k + 2 * i) / 360:.2f} s into LOCUS 9: the {len(T)} characters miss by {r:.2f} of 128 units; low bytes of the 150 values round it, calculated against heard: likeness {lock(i):.4f}")
j = i + PATH.index(WORD); rows = []
print("character | byte | 8-bit sound in 16 bits | noise calculated | value saved | its two bytes | heights calculated | heights heard")
for m, c in enumerate(WORD):
    v = (c - 128) * 256; z = v + int(q[j + m]); a, h = z & 255, z >> 8 & 255; rows.append((chr(c), c, v, int(q[j + m]), z, a, h, float(L[a]), float(L[h]), float(lo[j + m]), float(-hi[j + m]))); print(" | ".join(f"{t:.1f}" if isinstance(t, float) else str(t) for t in rows[-1]))
im, d = sheet(1480); X = [205 + 143 * m for m in range(6)]; mi = lambda t: f"{t:,}".replace("-", "−"); sg = lambda t: f"+{t}" if t > 0 else mi(t)
def head(y, n, t):
    if n: d.ellipse([18, y - 38, 70, y + 14], fill=BLUE); d.text((44, y - 12), str(n), font=font(34), fill="#0c0c0c", anchor="mm")
    words(d, 88 if n else 18, y, t, INK, 36)
def line(y, name, t, c=INK, n=35): words(d, 18, y, name, DIM, 34); [d.text((a, y), s, font=font(n), fill=c, anchor="ms") for a, s in zip(X, t)]
head(60, 0, "Six bytes of the file libcef.dll"); line(118, "Text", [r[0] for r in rows], GREEN, 46); line(168, "Byte", [str(r[1]) for r in rows])
head(250, 1, "Opened as 8-bit sound: (byte − 128) × 256"); line(304, "Value", [mi(r[2]) for r in rows])
head(386, 2, "Saved by Audacity, which adds dither"); line(440, "Dither", [sg(r[3]) for r in rows], ORANGE); line(490, "Value", [mi(r[4]) for r in rows]); line(540, "Bytes", [f"{r[5]}, {r[6]}" for r in rows])
head(622, 3, "The WAV file opened as A-law")
words(d, 88, 668, "Rings: calculated. Dots: heard in LOCUS 9", DIM, 34); Y = lambda h: 850 - h * 1.25; pts = []
for h in (-100, 0, 100): d.line([110, Y(h), 985, Y(h)], fill="#333333", width=2); d.text((100, Y(h)), mi(h), font=font(34), fill=DIM, anchor="rm")
for a, r in zip(X, rows): pts += [(a - 36, r[7], r[9]), (a + 36, r[8], r[10])]
d.line([(a, Y(g)) for a, _, g in pts], fill="#8a8a88", width=3)
for a, e, g in pts: ring(d, a, Y(e), 15, ORANGE, 5); d.ellipse([a - 7, Y(g) - 7, a + 7, Y(g) + 7], fill=BLUE)
words(d, 110, 1050, "Played at 360 values a second", DIM, 34)
head(1140, 4, "Slowed, and cut into twelve soundtracks"); S = 4716896; q0 = lambda v: 18 + v * 964 / 91344464
for a, e, t in ((0, 3 * S, "Game files"), (LIB, 91344464, "libcef.dll")): d.rectangle([q0(a), 1230, q0(e), 1260], fill="#3a3a38"); words(d, q0(a), 1215, t, INK, 34)
name = {2: "2", 14: "14", 6: "6", 3: "3 10", 1: "1", 15: "15", 12: "7 12", 8: "8", 0: "0 5", 13: "13", 4: "4", 9: "9 11"}
for v, s in name.items():
    a = max(FIRST[v], 0); d.rectangle([q0(a) + 2, 1268, q0(a + S) - 2, 1370], fill=ORANGE if v == 9 else BLUE); s = s.split()
    for t, z in enumerate(s): d.text((q0(a + S / 2), 1320 + (0 if len(s) == 1 else 44 * t - 22)), z, font=font(34), fill="#0c0c0c", anchor="mm")
g = q0(AT + LIB); arrow(d, g, 1440, g, 1374, GREEN); d.text((g - 24, 1440), "the six bytes", font=font(34), fill=GREEN, anchor="rs")
im.save(H + "/one-word.png", optimize=True)
