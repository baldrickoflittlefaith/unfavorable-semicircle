"""figure_belt.py: belt-20-table.png. Left: the rows. Right: the rule offset(next) = offset + size, for every pair of neighbouring rows."""
import numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
from confirm import load, level, rows, SR
fp = subprocess.run(["fc-match", "-f", "%{file}", "sans"], capture_output=True, text=True).stdout; F = lambda s: ImageFont.truetype(fp, s); INK, DIM, HUE = (232, 232, 232), (160, 160, 160), (57, 135, 229)
f = [l.rstrip("\n").split("\t")[4] for l in open("analysis/side-difference/list.tsv") if "BELT 20.mp4" in l][0]; T, n = .0052625, 34; y = level(load(f, "L", 274.46, 275.2073), 20, 20000); ph = max(np.arange(40)/40*T/n, key=lambda p: (rows(y, T, n, p)**2).mean()); M = rows(y, T, n, ph); M = M-np.median(M)
R = np.roll(M, -2, 1)                               # the row begins with the field "class"
im = Image.new("RGB", (1400, 800), (12, 12, 12)); d = ImageDraw.Draw(im); d.text((30, 16), "⊕BELT 20 at 4:34: the export table of an Unreal package".replace("⊕", ""), fill=INK, font=F(26))
lo, hi = np.percentile(R, [1, 99]); im.paste(Image.fromarray((np.clip((R-lo)/(hi-lo), 0, 1)*235+15).astype("u1")).resize((748, 564), Image.NEAREST).convert("RGB"), (30, 128)); w = 748/34
for a, b, t in ((0, 2, "class"), (2, 4, "super"), (4, 6, "outer"), (6, 8, "name"), (8, 10, "number"), (10, 12, "flags"), (12, 14, "size"), (14, 16, "offset"), (16, 22, "switches"), (22, 30, "identity"), (30, 34, "flags, switch")):
    x = 30+a*w; d.line([(x+2, 122), (30+b*w-3, 122)], fill=DIM, width=2); q = d.textlength(t, font=F(12)); d.text((x+(b-a)*w/2-q/2, 100), t, fill=INK, font=F(12))
d.text((30, 64), "141 rows of 34 two-byte values. Light = high, dark = low", fill=INK, font=F(17)); W = .267; s, o = M[:-1, 14], M[:-1, 16]; u = ((o+s)/W) % 1; v = (M[1:, 16]/W) % 1; v = np.where(v-u > .5, v-1, np.where(u-v > .5, v+1, v)); x0, y0, L = 860, 128, 480
d.text((x0, 64), "Offset of the next row against offset + size", fill=INK, font=F(17)); d.rectangle([x0, y0, x0+L, y0+L], outline=(70, 70, 70)); d.line([(x0, y0+L), (x0+L, y0)], fill=(95, 95, 95), width=2)
for a, b in zip(u, v):
    if 0 <= b <= 1: X, Y = x0+a*L, y0+L-b*L; d.ellipse([X-5, Y-5, X+5, Y+5], fill=HUE, outline=(12, 12, 12))
for k in (0, .5, 1): d.text((x0+k*L-8, y0+L+8), f"{k:g}", fill=DIM, font=F(14)); d.text((x0-30, y0+L-k*L-9), f"{k:g}", fill=DIM, font=F(14))
d.text((x0, y0+L+34), "Offset + size of a row, in turns of the largest number", fill=DIM, font=F(15)); d.text((x0, y0+L+56), "Upward: offset heard in the next row. Gray line: the rule", fill=DIM, font=F(15)); d.text((30, 712), "Each line is one row of 5.2625 ms; time runs downward. Field names are from Unreal's source.", fill=DIM, font=F(15)); d.text((30, 736), "Whether a height is one two-byte number or parts of two neighboring ones is not settled.", fill=DIM, font=F(15))
im.save("analysis/table-rows/belt-20-table.png"); print("within 0.1 of the rule: %d of %d" % ((abs(v-u) < .1).sum(), len(u)))
