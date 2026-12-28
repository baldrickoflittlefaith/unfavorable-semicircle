#!/usr/bin/env python3
"""short_messages.py: reads the marks of PORT, RUN and NODE from the enlarged corners of their pictures and draws them large enough to read, each letter under its eight marks.
Run from the project folder: python3 -B analysis/audit/short_messages.py > analysis/audit/short_messages.txt
Input: analysis/widths-and-delock/pictures/{port,run,node}-message.png (repeated frames already taken out). A grey frame starts a letter; the next eight frames are its number, white 1 and black 0."""
from PIL import Image, ImageDraw, ImageFont
P = "analysis/widths-and-delock/pictures/"
F = lambda s: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", s)
def marks(name, cell, row, start):
    im = Image.open(f"{P}{name}-message.png").convert("RGB"); y = row * cell + cell // 2
    c = [im.getpixel((x * cell + cell // 2, y)) for x in range(im.size[0] // cell)]
    out, i = [], start
    while i + 8 <= len(c):
        bits = c[i:i + 8]
        if any(max(b) - min(b) > 60 or 60 < sum(b) / 3 < 195 for b in bits): break   # a coloured or grey pixel: the message is over
        out.append([int(sum(b) > 382) for b in bits]); i += 9
    return out
M = {"PORT": marks("port", 14, 0, 18), "RUN": marks("run", 8, 0, 0), "NODE": marks("node", 24, 0, 0) + marks("node", 24, 3, 0)}
read = {k: "".join(chr(int("".join(map(str, b)), 2)) for b in v) for k, v in M.items()}
for k, v in read.items(): print(k, len(v), "characters:", repr(v))
lines = []
for k, v in M.items():
    row = []
    for b, ch in zip(v, read[k]):
        row.append((b, ch))
        if k == "RUN" and sum(c == " " for _, c in row) == 2 or k == "NODE" and len(row) == 4: lines.append((k, row)); row = []   # NODE's words stand in two rows of the picture
    if row: lines.append((k, row))
W, C, X0 = 1000, 100, 150; H = 170; im = Image.new("RGB", (W, H * len(lines) + 10), "#0c0c0c"); d = ImageDraw.Draw(im); before = None
for n, (k, row) in enumerate(lines):
    y = n * H + 24
    if k != before: d.text((14, y + 6), k, font=F(38), fill="#e8a33d")
    before = k
    for i, (b, ch) in enumerate(row):
        x = X0 + i * C
        for j, on in enumerate(b): d.rectangle((x + j * 11, y, x + j * 11 + 9, y + 54), fill="#ffffff" if on else "#0c0c0c", outline="#777777")
        d.text((x + 44, y + 62), "space" if ch == " " else ch, font=F(24 if ch == " " else 54), fill="#8a8a8a" if ch == " " else "#ffffff", anchor="ma")
im.save("analysis/audit/short-messages.png"); print("drawn:", im.size)
