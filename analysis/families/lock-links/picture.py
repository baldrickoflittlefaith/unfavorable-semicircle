"""Draws UPRIGHT beside the same view of DELOCK, at the place upright3.py found. Run after it:
python3 -I analysis/families/lock-links/picture.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
from PIL import ImageDraw, ImageFont
Z = np.load(HERE + "/work/upright.npz"); Q = np.load(HERE + "/work/upright3.npz"); A, D, P = Z["A"], Z["D"], Q["P"]; s, r, c = float(Q["s"]), int(Q["r"]), int(Q["c"]); z = 10; M = 20; T = 44
lv = lambda a: ((a - np.percentile(a, 2)) / (np.percentile(a, 98) - np.percentile(a, 2))).clip(0, 1) * 255
big = lambda a: Image.fromarray(lv(a).astype(np.uint8)).resize((50 * z, 50 * z), 0).convert("RGB")
W = Image.new("RGB", (3 * 500 + 4 * M, 500 + T + M), "white"); d = ImageDraw.Draw(W); font = ImageFont.load_default(22)
one = Image.fromarray(lv(D).astype(np.uint8)).resize((500, 500), 0).convert("RGB")
for k, (im, t) in enumerate(((one, "DELOCK, whole"), (big(P), "DELOCK repeated, UPRIGHT's view"), (big(A), "UPRIGHT, frames averaged"))): W.paste(im, (M + k * (500 + M), T)); d.text((M + k * (500 + M), 10), t, "black", font)
# DELOCK's middle square: rows 34 to 60, columns 39 to 65
R = lambda x0, x, y: d.rectangle([x0 + x[0], T + y[0], x0 + x[1], T + y[1]], outline=(255, 140, 0), width=4)
R(M, (39 * 5, 66 * 5), (34 * 5, 61 * 5)); x = [(q - c) * s * z for q in (39, 66)]
for k in (1, 2):
    y = [(q + 100 - r) * s * z for q in (34, 61)]; R(M + k * (500 + M), x, y)
W.save(HERE + "/upright-delock.png"); print("middle square in UPRIGHT: columns %.1f to %.1f, rows %.1f to %.1f" % (x[0] / z, x[1] / z, y[0] / z, y[1] / z), "; again at rows %.1f to %.1f" % tuple((q - r) * s for q in (34, 61)))
