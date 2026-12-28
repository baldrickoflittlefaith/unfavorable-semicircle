"""Draws the page's three figures on the sound from table.npz (table.py), and cuts the sound of the table.
   nice python -B analysis/locus-page/v4/figure.py FOLDER_WITH_THE_VIDEOS
table-steps.png: six bytes of the CRC-32 table followed from the formula to the sound of LOCUS 6. table-heard.png: 24 bytes of it, byte heights only. cuts.png: the WAV file and the twelve soundtracks cut from it.
table.mp3: ten seconds of LOCUS 6 from 2:07:25; the table lasts 5.7 seconds and begins after 2.3."""
import glob, os, subprocess, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/../v2"); sys.path.insert(0, H + "/../../shorter-pages")
from follow import FIRST, LIB, L
from kit import font, sheet, words, ring, arrow, INK, DIM, ORANGE, BLUE, GREEN
z = np.load(H + "/table.npz"); T, q, lo, hi = z["T"], z["q"], z["lo"], z["hi"]; mi = lambda t: f"{t:,}".replace("-", "−"); sg = lambda t: f"+{t}" if t > 0 else mi(t)
at = 772; rows = []
for j in range(at, at + 6): v = (int(T[j]) - 128) * 256; s = v + int(q[j]); a, h = s & 255, s >> 8 & 255; rows.append((int(T[j]), v, int(q[j]), s, a, h, float(L[a]), float(L[h]), float(lo[j]), float(hi[j])))
print("bytes", at + 1, "to", at + 6, "of the table | byte | 8-bit sound in 16 bits | dither | saved | two bytes | calculated | heard"); [print(*(f"{t:.1f}" if isinstance(t, float) else t for t in r), sep=" | ") for r in rows]
im, d = sheet(1010); X = [215 + 141 * m for m in range(6)]
def head(y, n, t): d.ellipse([18, y - 38, 70, y + 14], fill=BLUE); d.text((44, y - 12), str(n), font=font(34), fill="#0c0c0c", anchor="mm"); words(d, 88, y, t, INK, 36)
def line(y, name, t, c=INK, n=35): words(d, 18, y, name, DIM, 34); [d.text((a, y), s, font=font(n), fill=c, anchor="ms") for a, s in zip(X, t)]
words(d, 18, 50, "Six bytes calculated from the formula of CRC-32", INK, 36); line(112, "Byte", [str(r[0]) for r in rows], GREEN, 42)
head(196, 1, "Opened as 8-bit sound: (byte − 128) × 256"); line(250, "Value", [mi(r[1]) for r in rows])
head(332, 2, "Saved by Audacity, which adds dither"); line(386, "Dither", [sg(r[2]) for r in rows], ORANGE); line(436, "Value", [mi(r[3]) for r in rows]); line(486, "Bytes", [f"{r[4]}, {r[5]}" for r in rows], INK, 31)
head(568, 3, "The WAV file opened as A-law"); words(d, 88, 614, "Rings: calculated. Dots: heard in LOCUS 6", DIM, 34); Y = lambda h: 800 - h * 1.15; pts = []
for h in (-100, 0, 100): d.line([110, Y(h), 985, Y(h)], fill="#333333", width=2); d.text((100, Y(h)), mi(h), font=font(34), fill=DIM, anchor="rm")
for a, r in zip(X, rows): pts += [(a - 36, r[6], r[8]), (a + 36, r[7], r[9])]
d.line([(a, Y(g)) for a, _, g in pts], fill="#8a8a88", width=3)
for a, e, g in pts: ring(d, a, Y(e), 15, ORANGE, 5); d.ellipse([a - 7, Y(g) - 7, a + 7, Y(g) + 7], fill=BLUE)
words(d, 110, 982, "Played at 360 values a second", DIM, 34); im.save(H + "/table-steps.png", optimize=True)
# 24 bytes
im, d = sheet(600); words(d, 18, 50, "24 bytes of the table in LOCUS 6", INK, 36); words(d, 18, 100, "Rings: calculated. Dots: heard", DIM, 34); Y = lambda h: 350 - h * 1.6; X = [135 + 36 * m for m in range(24)]; n0 = 400
for h in (-100, 0, 100): d.line([110, Y(h), 985, Y(h)], fill="#333333", width=2); d.text((100, Y(h)), mi(h), font=font(34), fill=DIM, anchor="rm")
E = [float(L[((int(T[j]) - 128) * 256 + int(q[j])) >> 8 & 255]) for j in range(n0, n0 + 24)]; G = [float(v) for v in hi[n0:n0 + 24]]
d.line([(a, Y(g)) for a, g in zip(X, G)], fill="#8a8a88", width=3)
for a, e, g in zip(X, E, G): ring(d, a, Y(e), 14, ORANGE, 5); d.ellipse([a - 7, Y(g) - 7, a + 7, Y(g) + 7], fill=BLUE)
words(d, 110, 582, f"Bytes {n0 + 1} to {n0 + 24} of 1,024, 0.13 seconds", DIM, 34); im.save(H + "/table-heard.png", optimize=True); print("24 bytes, likeness", round(float(np.corrcoef(E, G)[0, 1]), 4))
# the cuts
S = 4716896; END = LIB + 73048064; q0 = lambda v: 18 + v * 964 / END; im, d = sheet(560); A, B, C = 2485312, 3596616, 17266256
words(d, 18, 50, "One WAV file, 91.3 million values", INK, 36)
for a, e, c in ((0, A, "#7a7a78"), (A, B, "#b9b9b6"), (B, C, "#7a7a78"), (LIB, END, "#55555a")): d.rectangle([q0(a) + 1, 150, q0(e) - 1, 196], fill=c)
words(d, 18, 132, "Game", INK, 34); words(d, q0(LIB), 132, "libcef.dll", INK, 34)
name = {2: "2", 14: "14", 6: "6", 3: "3 10", 1: "1", 15: "15", 12: "7 12", 8: "8", 0: "0 5", 13: "13", 4: "4", 9: "9 11"}
run = {2: 0, 14: 0, 6: 0, 3: 1, 1: 1, 15: 1, 12: 1, 8: 1}; col = [GREEN, BLUE, ORANGE]
for k in range(7):
    a = max(FIRST[0], 0) + k * S; d.rectangle([q0(a) + 2, 212, q0(a + S) - 2, 316], outline="#77675c", width=2)
for v, s in name.items():
    a = max(FIRST[v], 0); d.rectangle([q0(a) + 2, 212, q0(a + S) - 2, 316], fill=col[run.get(v, 2)]); s = s.split()
    for t, w in enumerate(s): d.text((q0(a + S / 2), 264 + (0 if len(s) == 1 else 44 * t - 22)), w, font=font(34), fill="#0c0c0c", anchor="mm")
for y, c, t in ((380, GREEN, "First run of equal cuts"), (430, BLUE, "Second run"), (480, ORANGE, "Third run; outlined: played by no video")): d.rectangle([18, y - 28, 50, y + 4], fill=c); words(d, 68, y, t, INK, 34)
g = q0((C + LIB) / 2); d.rectangle([q0(C) + 1, 150, q0(LIB) - 1, 196], outline="#ffffff", width=2); words(d, 18, 538, "White outline: 1,030,144 bytes not identified", DIM, 34); im.save(H + "/cuts.png", optimize=True)
f = glob.glob(f"{sys.argv[1]}/♐LOCUS 6-*.webm")[0]; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "7645", "-t", "10", "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-map_metadata", "-1", "-fflags", "+bitexact", "-c:a", "libmp3lame", "-q:a", "3", H + "/table.mp3"], check=True)
