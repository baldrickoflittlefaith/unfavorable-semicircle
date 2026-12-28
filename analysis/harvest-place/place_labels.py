"""Draws place.png again with letters that can be read on a phone. From the project folder: python3 -B analysis/harvest-place/place_labels.py"""
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/TTF/DejaVuSans.ttf'  # any plain font
src = Image.open('analysis/harvest-place/place.png').convert('RGB')
font = lambda n: ImageFont.truetype(FONT, n)
parts = [('HARVEST, the bottom panel', 44), ('The place found, north at the top', 467), ('Water there (blue), 1984 to 2021', 889), ('HARVEST with those shores in red', 1312)]
top, w, h = 58, 868, 373
out = Image.new('RGB', (w, (top + h + 14) * 4), (252, 252, 250)); d = ImageDraw.Draw(out)
for i, (title, y) in enumerate(parts):
    at = i * (top + h + 14)
    d.text((4, at + 8), title, fill=(0, 0, 0), font=font(38))
    out.paste(src.crop((17, y, 17 + w, y + h)), (0, at + top))
    if i == 1: d.rectangle((14, at + top + 300, 128, at + top + 346), fill=(36, 54, 56)); d.text((20, at + top + 300), '2 km', fill=(255, 255, 255), font=font(38), stroke_width=2, stroke_fill=(0, 0, 0))
out.save('analysis/harvest-place/place-labels.png', optimize=True); print(out.size)
