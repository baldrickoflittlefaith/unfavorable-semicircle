"""Pictures of the bright dots alone (highest colour 200 or more; DUAL's dots are darker and drop out). Colours from the 2022 copy.   PY -B analysis/golden-strip/figure.py
fig-panels-run-on.png: the bottom of GOLDEN, all rows.  fig-two-versions.png: the strip's left half, even rows, odd rows, and odd rows moved by a third of a spacing."""
import sys; sys.path.insert(0, "analysis/golden-strip")
from lib import *; from PIL import Image, ImageDraw, ImageFont
import matplotlib; F = lambda n: ImageFont.truetype(matplotlib.get_data_path()+"/fonts/ttf/DejaVuSans.ttf", n)
BG = (12, 12, 12); g = golden(True); B = np.where(lit(g)[..., None] > 0, g, 0)
def soft(a, sy, sx, f): return np.maximum(np.clip(np.stack([gaussian_filter(a[..., c].astype(float), (sy, sx)) for c in range(3)], 2)*f, 0, 255), 12).astype(np.uint8)
def big(a, fy, fx): return Image.fromarray(a).resize((a.shape[1]*fx, a.shape[0]*fy), Image.NEAREST)
def page(items, name, W, note=36):
    H = sum(12+note*1.5*len(t.split("\n"))+im.height for t, im, _ in items)+16; o = Image.new("RGB", (W, int(H)), BG); d = ImageDraw.Draw(o); y = 6
    for t, im, marks in items:
        for l in t.split("\n"): d.text((12, y), l, font=F(note), fill=(235, 235, 235)); y += int(note*1.4)
        y += 6; o.paste(im, ((W-im.width)//2, int(y))); x0 = (W-im.width)//2
        for m in marks: d.line([(x0+m[0], y+m[1]), (x0+m[2], y+m[3])], fill=(255, 255, 255), width=3)
        y += im.height+6
    o.save("analysis/golden-strip/"+name)
low = soft(B[500:769], .7, .7, 2.2); im = big(low, 2, 2); e = (675-500)*2
page([("Bright dots only, rows 500 to 768\nTicks: where the strip begins", im, [(-22, e, -4, e), (im.width+4, e, im.width+22, e)])], "fig-panels-run-on.png", 1600)
E, O = B[676:768:2, :384], B[677:768:2, :384]; mv = np.zeros_like(O); mv[:, 23:] = O[:, :384-23]
S = lambda a: big(soft(a, .6, 1, 1.9), 8, 3)
page([("Strip, left half: even rows", S(E), []), ("Odd rows", S(O), []), ("Odd rows, moved 23 columns right", S(mv), [])], "fig-two-versions.png", 1200, 40)
