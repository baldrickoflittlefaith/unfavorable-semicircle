"""Draws the page's own figures. Run from the project folder:
nice python3 -B analysis/google-plus-page/draw.py [SCREENSHOT OF THE SAVED POST 2]"""
import sys
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
BG, INK, DIM, ORANGE, BLUE = "#0c0c0c", "#f3f3f1", "#a5a5a2", "#ff8a3d", "#5aa9ff"; O = "analysis/google-plus-page/"
font = lambda n, f="Noto Sans": ImageFont.truetype(font_manager.findfont(f), n)
def cells(d, x, y, w, h, signs, colour, n=44):
    for i, c in enumerate(signs):
        d.rounded_rectangle([x + i * w + 3, y, x + (i + 1) * w - 3, y + h], 8, outline=colour if c not in "Ç?" else ORANGE, width=3)
        d.text((x + i * w + w / 2, y + h / 2), c, font=font(n, "DejaVu Sans Mono"), fill=INK if c not in "Ç?" else ORANGE, anchor="mm")
def cipher():
    im = Image.new("RGB", (1000, 590), BG); d = ImageDraw.Draw(im)
    posted = "kwws=22zzz1|Çxwxeh1frp"; back = "".join("?" if c == "Ç" else chr(ord(c) - 3) for c in posted)
    for r in range(2):
        a, b, y = posted[r * 11:r * 11 + 11], back[r * 11:r * 11 + 11], 60 + r * 285
        d.text((22, y - 12), "Posted", font=font(34), fill=DIM, anchor="ls"); cells(d, 20, y, 87, 80, a, DIM)
        d.text((22, y + 128), "Three places back", font=font(34), fill=BLUE, anchor="ls"); cells(d, 20, y + 140, 87, 80, b, BLUE)
    im.save(O + "cipher.png", optimize=True)
def numbers():
    im = Image.new("RGB", (1000, 560), BG); d = ImageDraw.Draw(im)
    for r, (parts, reads) in enumerate(((("8853", "2016", "3", "9"), ("⊕", "year", "day 3", "month 9")), (("9808", "2016", "23", "9"), ("♐", "year", "day 23", "month 9")))):
        x, y = 20, 30 + r * 265
        for p, t, w, c in zip(parts, reads, (270, 250, 210, 230), (ORANGE, BLUE, BLUE, BLUE)):
            d.rounded_rectangle([x + 4, y, x + w - 4, y + 105], 10, outline=c, width=4); d.text((x + w / 2, y + 52), p, font=font(68, "DejaVu Sans Mono"), fill=INK, anchor="mm")
            d.text((x + w / 2, y + 165), t, font=font(84 if t in "⊕♐" else 42, "DejaVu Sans" if t in "⊕♐" else "Noto Sans"), fill=c, anchor="mm"); x += w
    im.save(O + "numbers.png", optimize=True)
cipher(); numbers()
Image.open("sources/community-wiki/docs/2019-03-27_unfavorable_semicircle_-_Google+.png").convert("RGB").crop((289, 480, 1184, 745)).save(O + "empty-page.png", optimize=True)
if len(sys.argv) > 1: Image.open(sys.argv[1]).convert("RGB").crop((20, 52, 1080, 250)).save(O + "post-2.png", optimize=True)
