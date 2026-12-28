"""Draws the last two words and the end of the sentence of LOCUS 2 (sentence.png): expected and measured heights, from locus_steps.txt beside this script (locus_steps.py). Run from the project folder:
nice python3 -B analysis/files-as-sound/sentence.py"""
import sys; sys.path.insert(0, "analysis/shorter-pages")
import kit; from kit import *
R = [l.split(" | ") for l in open("analysis/files-as-sound/locus_steps.txt", encoding="utf-8") if l.count(" | ") == 5][1:]; R = R[29:]; assert "".join(r[0][1] for r in R) == " DOS mode."
im, d = sheet(760); L, U, Y = 110, 87, lambda v: 540 - v * 3.7
words(d, 20, 44, "Expected", BLUE, 36); ring(d, 212, 32, 15, BLUE, 5); words(d, 290, 44, "Heard in LOCUS 2", ORANGE, 36); d.ellipse([620, 22, 640, 42], fill=ORANGE)
for v in (0, 50, 100): d.line([L - 10, Y(v), 990, Y(v)], fill="#6a6a6a" if v == 0 else "#2c2c2e", width=3); d.text((L - 22, Y(v)), str(v), font=font(34), fill=DIM, anchor="rm")
for i, r in enumerate(R):
    x = L + U * i; e, h = ([float(v) for v in r[k].split()] for k in (4, 5))
    if i: d.line([x, 90, x, 650], fill="#1f1f22", width=2)
    for k in (0, 1): X = x + 22 + 42 * k; d.line([X, Y(0), X, Y(e[k])], fill="#4a4a4e", width=5); ring(d, X, Y(e[k]), 15, BLUE, 5); d.ellipse([X - 9, Y(h[k]) - 9, X + 9, Y(h[k]) + 9], fill=ORANGE)
    c = r[0][1]; d.text((x + U / 2 - 1, 700), "␣" if c == " " else c, font=font(50), fill=INK, anchor="mm") if c != " " else d.line([x + 22, 700, x + 22, 716, x + 62, 716, x + 62, 700], fill=INK, width=4)
kit.O = "analysis/files-as-sound/"; kit.save(im, "sentence.png")
