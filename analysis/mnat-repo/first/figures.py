"""april-cells.png: the clips of 10 April 2016 in their places in NIL, above the same places of BRILL.   python3 -I figures.py PROJECT"""
import csv, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
P = sys.argv[1] + "/"; O = P + "analysis/mnat-repo/first/"
z = np.load(P + "analysis/blends/data/clips-April.npz"); y, u, v = z["whole"].astype(float).T; y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224
H = {int(str(s)[1:]): q for s, q in zip(z["stem"], np.clip(np.stack([y + 1.402 * v, y - .344 * u - .714 * v, y + 1.772 * u], 1), 0, 255))}
b = np.asarray(Image.open(P + "sources/community-wiki/docs/BRILL_composite.full.png").convert("RGB"))[0]; a = np.full((1000, 3), 40, np.uint8); w = np.full((1000, 3), 12, np.uint8)
for r in csv.DictReader(open(O + "april-10-cells.tsv"), delimiter="\t"): c = int(r["cell_in_NIL"]); a[c] = H[int(r["title"])]; w[c] = (122, 184, 255) if r["listed_time_UTC"] else (255, 163, 71)
im = Image.new("RGB", (1040, 330), (12, 12, 12)); d = ImageDraw.Draw(im); F = ImageFont.load_default(17)
for t, x, y0, h in (("The clips of April 10, 2016, each in its place in NIL (0 to 948)", a, 10, 80), ("The first 1,000 videos of BRILL", b, 125, 80), ("Blue: clips with a listed time. Orange: clips placed by their letter and the clock in their title", w, 240, 30)):
    d.text((20, y0), t, fill=(230, 230, 230), font=F); im.paste(Image.fromarray(np.repeat(x[None], h, 0)), (20, y0 + 26))
im.save(O + "april-cells.png"); print(im.size)
