"""Draws every video of the original series in the order it was posted, one pixel each, with the seasons marked.
Run from the project folder: nice python3 -I analysis/original-series-bands/bands.py"""
import csv
from PIL import Image, ImageDraw, ImageFont
TALL, X, Y = 100, 3, 4   # videos in a column; how big a pixel is drawn
with open("analysis/videos.csv", encoding="utf-8") as f:
    rows = sorted((r for r in csv.DictReader(f) if r["series"] == "unnamed"), key=lambda r: int(r["order"]))
im = Image.new("RGB", (-(-len(rows) // TALL), TALL), "#0c0c0c")
starts, seen = [], {"7": 0}
for i, r in enumerate(rows):
    im.putpixel((i // TALL, i % TALL), (int(r["r"]), int(r["g"]), int(r["b"])))
    name = r["season"]
    if name == "7":
        seen["7"] += 1
        name = "7a" if seen["7"] <= 270 else "7b"
    if not starts or starts[-1][0] != name:
        starts.append((name, i))
im = im.resize((im.width * X, TALL * Y), Image.NEAREST)
out = Image.new("RGB", (im.width, im.height + 46), "#0c0c0c")
out.paste(im, (0, 46))
d, font = ImageDraw.Draw(out), ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", 30)
for (name, a), (_, b) in zip(starts, starts[1:] + [("", len(rows))]):
    x0, x1 = a / TALL * X, b / TALL * X
    if name != "1":
        d.line((x0, 38, x0, 45), fill="#a5a5a2", width=2)
    if x1 - x0 > d.textlength(name, font) + 8:   # the small ones have no room for a number
        d.text(((x0 + x1) / 2, 19), name, fill="#f3f3f1", font=font, anchor="mm")
out.save("analysis/original-series-bands/bands.png")
print(len(rows), "videos,", len(starts), "series:", *(f"{n} from {i}" for n, i in starts))
