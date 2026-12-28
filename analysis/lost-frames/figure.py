"""After thumbs.py. Draws lost-dots-witnesses.png, and who-has-the-dots.png: the same numbers in the single video, in BRILL 49999 and in BRINE; and the short BRILL 49999 beside the last frame of the long one.
PYTHON -B analysis/lost-frames/figure.py"""
from lib import *
from PIL import Image, ImageDraw
import json
B = brill(); f = glob.glob("one-offs/second-channel/*BRILL 49999-D9X9*.webm")[0]; v = np.concatenate(list(pieces(f))); at = {int(38 * k / 30 + .35): k for k in range(len(v))}
w = np.concatenate(list(pieces(glob.glob("brine/BRINE 2-*.webm")[0]))); br = {int(20000 + np.floor(1.85 * k - 2.9)): k for k in range(len(w))}
def rgbframe(x):
    c = x.astype(np.float32); m = rgb(np.moveaxis(x, 0, -1).reshape(-1, 3)).reshape(50, 50, 3); return m.astype(np.uint8)
num = [n for n in range(23000, 29000, 499) for n in range(n, n + 30) if n in B and n in at and n in br and 25 < np.median(v[at[n]][0]) < 110]; num = [min(num, key=lambda n: abs(n - a)) for a in (23000, 24500, 26000, 27500)]
rows = [("Saved video", [list(pieces(B[n], 1, 1))[0][0] for n in num] + [list(pieces("one-offs/second-channel/BRILL 49999-T52oX_Onz2A.webm", 2, 1))[0][0]]), ("BRILL 49999, long", [v[at[n]] for n in num] + [v[-1]]), ("BRINE 2", [w[br[n]] for n in num] + [None])]
z = 5; W = 170; I = Image.new("RGB", (W + 5 * (50 * z + 10) + 10, 34 + 3 * (50 * z + 10)), "white"); d = ImageDraw.Draw(I)
from PIL import ImageFont
F = ImageFont.load_default(18)
for j, n in enumerate(num + ["49999 (short)"]): d.text((W + j * (50 * z + 10) + 125, 17), f"BRILL {n}", fill="black", font=F, anchor="mm")
for i, (t, r) in enumerate(rows):
    y = 34 + i * (50 * z + 10); d.text((10, y + 125), t.replace(", ", ",\n"), fill="black", font=F, anchor="lm")
    for j, x in enumerate(r):
        if x is not None: I.paste(Image.fromarray(rgbframe(x)).resize((50 * z, 50 * z), 0), (W + j * (50 * z + 10), y))
        else: d.text((W + j * (50 * z + 10) + 125, y + 125), "not shown", fill=(110, 110, 110), font=F, anchor="mm")
I.save("analysis/lost-frames/who-has-the-dots.png"); print(num)
# labels for thumbs.png
T = Image.open(WORK + "thumbs.png").convert("RGB"); L = Image.new("RGB", (T.width + 170, T.height + 30), "white"); L.paste(T, (170, 30)); d = ImageDraw.Draw(L)
for j, n in enumerate((40210, 40182, 40208, 40183, 40181, 37067)): d.text((170 + 14 + j * 264 + 125, 15), f"BRILL {n}", fill="black", font=F, anchor="mm")
d.text((10, 170), "Copies made\nin February\n2016", fill="black", font=F, anchor="lm"); d.text((10, 430), "BRILL 49999,\nlong", fill="black", font=F, anchor="lm"); 
for j in (3, 5): d.text((170 + 14 + j * 264 + 125, 435), "not shown", fill="white", font=F, anchor="mm")
L.save("analysis/lost-frames/lost-dots-witnesses.png")
