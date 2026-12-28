#!/usr/bin/env python3
"""broad_words.py: enlarges the two parts of BROAD's picture in which community members read "DOG" and "LUNA". Nothing is added but the headings.
Run from the project folder: python3 -B analysis/audit/broad_words.py"""
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 30); im = Image.new("RGB", (1000, 860), "#1c1c1e"); d = ImageDraw.Draw(im); y = 10
for name, word in (("broad_dog", "DOG"), ("broad_luna", "LUNA")):
    p = Image.open(f"sources/community-wiki/docs/{name}.png").convert("RGB"); k = 960 // max(p.size[0], 180)
    d.text((20, y), f'Read as "{word}"', font=F, fill="#e8a33d"); p = p.resize((p.size[0] * k, p.size[1] * k), Image.NEAREST); im.paste(p, (20, y + 48)); y += 48 + p.size[1] + 24
im.crop((0, 0, 1000, y)).save("analysis/audit/broad-words.png"); print(y)
