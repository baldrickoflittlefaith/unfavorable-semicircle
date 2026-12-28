"""figure.py   Draws pieces.png.   nice python3 -B analysis/poem-blocks/figure.py"""
from PIL import Image, ImageDraw, ImageFont
from lib import *
from pieces import parse, choices
FD = "/usr/share/fonts/liberation/Liberation"; mono = ImageFont.truetype(FD + "Mono-Bold.ttf", 52); t = ImageFont.truetype(FD + "Sans-Bold.ttf", 42); n = ImageFont.truetype(FD + "Sans-Regular.ttf", 38)
OR, WH, GR = "#ff9a3c", "#ffffff", "#b4b4b4"; pc = choices(TEXT, parse(real, real.b)[2])[0]; a = "".join(pc[:0]); k = pos = 0
want = TEXT.index("A synchronized")
while pos < want: pos += len(pc[k]); k += 1
rows = []
while pc[k] != "\r\n": rows.append(pc[k]); k += 1
CW, RH = 38, 58; y0 = 190; H1 = y0 + RH * len(rows); im = Image.new("RGB", (1080, H1 + 470), "#0c0c0c"); d = ImageDraw.Draw(im)
d.text((40, 30), "Line 9 of the poem, one piece in each row", font=t, fill=WH); d.text((40, 88), "white: one character", font=n, fill=WH); d.text((440, 88), "orange: a run to the next space", font=n, fill=OR)
x = 40
for r, p in enumerate(rows):
    y = y0 + r * RH; c = OR if len(p) > 1 else WH
    for q, ch in enumerate(p):
        X = x + q * CW
        if ch == " ": d.line((X + 5, y + 40, X + 5, y + 48, X + 31, y + 48, X + 31, y + 40), fill=c, width=4)
        else: d.text((X, y - 4), ch, font=mono, fill=c)
    x += (len(p) - 1) * CW
y = H1 + 40; d.text((40, y), "Steps that break the rule, of 609", font=t, fill=WH); y += 70
for lab, lo, hi, c in (("Rule: run to the next space", 10, 10, OR), ("Same, but run stops before the space", 45, 45, GR), ("Rule on 200 shuffles: 107 or more", 107, 107, GR)):
    d.text((40, y), lab, font=n, fill=WH); d.rectangle((40, y + 50, 40 + hi * 8, y + 76), fill=c); d.text((40 + hi * 8 + 16, y + 40), str(hi), font=n, fill=WH); y += 105
im.save(H + "/pieces.png", optimize=True); print(im.size, rows)
