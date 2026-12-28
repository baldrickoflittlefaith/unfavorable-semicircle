"""figure.py: brine-12-rows.png and broad-rows.png. The sound laid out in rows of the length found; dark = low value, light = high."""
import glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
from confirm import load, level, rows, SR
import subprocess
BG, INK, DIM = (12, 12, 12), (232, 232, 232), (160, 160, 160)
fp = subprocess.run(["fc-match", "-f", "%{file}", "sans"], capture_output=True, text=True).stdout; font = lambda s: ImageFont.truetype(fp, s)
def grey(M, w, h, p=(1, 99)):
    lo, hi = np.percentile(M, p); return Image.fromarray((np.clip((M-lo)/(hi-lo), 0, 1)*225+20).astype("u1")).resize((w, h), Image.NEAREST).convert("RGB")
# BRINE 12: left less 0.594 times right
f = glob.glob("brine/BRINE 12-*")[0]; y = level(load(f, "L", 0, 14)-.594*load(f, "R", 0, 14), 2, 2450)
im = Image.new("RGB", (1400, 860), BG); d = ImageDraw.Draw(im); d.text((30, 18), "BRINE 12: two runs of nearly equal rows", INK, font(26)); x0 = 30
for n, t0, N, t in ((432, 1.987-6*.0864, 92, "Rows of 432 values (0.0864 s), from 1.47 s"), (256, 8.806-8*.0512, 52, "Rows of 256 values (0.0512 s), from 8.40 s")):
    w = n*2 if n == 432 else 440; z = y[int(t0*SR):]; M = rows(z, n/5000, n)[:N]; im.paste(grey(M, w, 736), (x0, 92)); d.text((x0, 58), t, INK, font(18)); x0 += w+36
d.text((30, 834), "Each line is one row, time runs downward. 5,000 values a second. The rows before and after are other content.", DIM, font(15)); im.save("analysis/table-rows/brine-12-rows.png")
# BROAD 0
f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*BROAD 0-*.webm")[0]; C = 4419.2
im = Image.new("RGB", (1400, 560), BG); d = ImageDraw.Draw(im); d.text((30, 18), "BROAD: rows of whole numbers of values, at 4,419.20 values a second", INK, font(26)); x0 = 30
for n, a, N, t in ((20, 1362, 200, "20 values, 22:42"), (18, 1376, 200, "18 values, 22:56"), (24, 2125, 200, "24 values, 35:25"), (36, 946.4, 60, "36 values, 15:46"), (18, 1376, 200, "19 values, 22:56 (wrong)")):
    k = 19 if "wrong" in t else n; T = k/C; z = level(load(f, "L", a-.1, a+N*T+.3), .5, C*.499)[int(.1*SR):]; ph = max(np.arange(20)/20/C, key=lambda p: rows(z, T, k, p)[:N].std()); im.paste(grey(rows(z, T, k, ph)[:N], 244, 420), (x0, 92)); d.text((x0, 62), t, INK, font(17)); x0 += 274
d.text((30, 526), "Upright bands are places in the row that keep their value. At a wrong length (right) they vanish. Each line is one row, time runs downward.", DIM, font(15)); im.save("analysis/table-rows/broad-rows.png")
