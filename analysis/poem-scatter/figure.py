"""figure.py FONTFILE   Draws page.png: the whole page, the poem's path marked.   python3 -B analysis/poem-scatter/figure.py FONT.ttf"""
import sys
from PIL import Image, ImageDraw, ImageFont
X, Y, L, U = 11, 11, 40, 40; T = [l.rstrip("\n").split("\t") for l in open("analysis/poem-scatter/table.tsv", encoding="utf-8")][1:]
im = Image.new("RGB", (236 * X + 2 * L, 513 * Y + 2 * U), "#0c0c0c"); d = ImageDraw.Draw(im); f = ImageFont.truetype(sys.argv[1], 14); g = ImageFont.truetype(sys.argv[1], 18)
at = lambda r: (L + (int(r[2]) - .5) * X, U + (int(r[1]) - .5) * Y)
P = sorted((r for r in T if r[7] != ""), key=lambda r: int(r[7])); pts = [at(r) for r in P]; d.line(pts, fill="#8a4a10", width=17, joint="curve"); [d.ellipse((x - 8, y - 8, x + 8, y + 8), fill="#8a4a10") for x, y in pts]
for r in T:
    if r[6] == "edge": continue
    x, y = at(r); s = r[3]; on = r[7] != ""
    if s.startswith("sym"): d.rectangle((x - 3, y - 3, x + 3, y + 3), fill="#ffe2c0" if on else "#969696")
    elif not s.startswith("<"): d.text((x, y), s, font=g if on else f, fill="#ffffff" if on else "#c4c4c4", anchor="mm")
im.save("analysis/poem-scatter/page.png", optimize=True); print(im.size)
c = im.crop((L, U, L + 60 * X, U + 60 * Y)); c.save(sys.argv[2]) if len(sys.argv) > 2 else None
im.resize((390, int(390 * im.size[1] / im.size[0])), Image.LANCZOS).save(sys.argv[3]) if len(sys.argv) > 3 else None
