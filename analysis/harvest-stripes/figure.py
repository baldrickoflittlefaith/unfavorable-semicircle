"""HARVEST's rectangle and GOLDEN's, each beside the best place found, in the highest channel. The places are read from harvest.txt and known.txt.
   python3 -B analysis/harvest-stripes/figure.py     (numpy, Pillow; project folder)"""
import glob, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
H = "analysis/harvest-stripes/"; C = "viewer/composites/"; rd = lambda p: np.fromfile(p, np.uint8).reshape(-1, 3)
def joined(n):
    d, s = n.split(" ", 1); f = glob.glob(f"{C}{d}/{s}-*.rgb") if d == "series" else [f"{C}{d}/{s}.rgb"]
    return np.concatenate([rd(p).max(1) for p in sorted(f, key=lambda p: int(re.search(r"-(\d+)\.rgb", p)[1]) if d == "series" else 0)])
def place(file, name, h, w):
    L = open(H + file).read().split("\n"); i = L.index(name); m = re.match(r"   A: (.+) (\d+) row step (-?\d+) column step (-?\d+), ([\d.]+) of a row .*unused rows: averages (-?[\d.]+), detail (-?[\d.]+)", L[i + 1])
    n, t, D, s, f, av, de = m[1], int(m[2]), int(m[3]), int(m[4]), float(m[5]), m[6], m[7]; x = joined(n).astype(float)
    q = t + np.round((np.arange(h) - (h - 1) / 2)[:, None] * D).astype(int) - round((w - 1) / 2 * s) + np.arange(w)[None] * s
    return n.split(" ", 1)[1].upper(), (1 - f) * x[q] + f * x[np.clip(q + D, 0, len(x) - 1)], av, de
h = rd(C + "one-offs/harvest.rgb").reshape(700, 750, 3)[:, np.arange(750) % 15 != 8].max(2)[39:138, 36:110]; g = rd(C + "one-offs/golden.rgb").reshape(769, 769, 3).max(2)[0:104:2, 643:769:2]
try: big, small = (ImageFont.truetype("DejaVuSans.ttf", n) for n in (20, 17))
except OSError: big = small = ImageFont.load_default(17)
im = Image.new("RGB", (1180, 640), (12, 12, 12)); d = ImageDraw.Draw(im)
for k, (title, a, file, name) in enumerate((("Known case: GOLDEN", g, "known.txt", "GOLDEN's rectangle"), ("HARVEST", h, "harvest.txt", "HARVEST's rectangle"))):
    n, b, av, de = place(file, name, *a.shape); x0 = 24 + k * 590; d.text((x0, 16), title, (240, 240, 240), big)
    for j, (cap, v) in enumerate((("Rectangle", a.astype(float)), (f"Best place, in {n}", b))):
        v = np.argsort(np.argsort(v.ravel(), kind="stable")).reshape(v.shape) / v.size * 255                       # brightness by rank, as only the order is compared
        im.paste(Image.fromarray(v.astype(np.uint8)).resize((260, 440), Image.NEAREST), (x0 + j * 276, 84)); d.text((x0 + j * 276, 54), cap, (215, 215, 215), small)
    d.text((x0, 540), f"Unused rows: averages of the rows {av}, detail inside {de}", (240, 240, 240), small); d.text((x0, 568), "Required: 0.95 and 0.30", (180, 180, 180), small)
d.text((24, 606), "Highest of red, green and blue only. Brightness is shown by rank, from the darkest pixel to the brightest", (180, 180, 180), small)
im.save(H + "places.png")
