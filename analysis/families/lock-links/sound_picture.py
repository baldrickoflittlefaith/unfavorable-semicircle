"""Draws how well each 15 seconds of DELOCK fits every place in REDLOC, at the speed and pitch sound_fine.py found.
python3 -I analysis/families/lock-links/sound_picture.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from sound import *
from PIL import ImageDraw, ImageFont
Q, PITCH = 1.524, -17; d = features(power(wave(find("*DELOCK*"), 40))); r = features(power(wave(find("REDLOC*"), 42)), Q); L = Long(r, len(d)); n = SEC * FPS
X0, H, TOP = 230, 62, 64; W = Image.new("RGB", (1400, TOP + 8 * H + 70), "white"); g = ImageDraw.Draw(W); f, h = ImageFont.load_default(24), ImageFont.load_default(18); sx = (1400 - X0 - 30) / 230
g.text((20, 16), "Where each 15 seconds of DELOCK fits best in REDLOC", "black", f)
for i in range(8):
    m, st = match(d[i * n:(i + 1) * n], L); k = m[:, PITCH + 48]; x = X0 + (st / FPS * Q) * sx; y = TOP + (i + 1) * H - 6 - k.clip(0) * 150; j = int(k.argmax())
    g.text((20, TOP + i * H + 30), f"DELOCK {40 + i * SEC}-{55 + i * SEC} s", "black", h); g.line(list(zip(x.tolist(), y.tolist())), fill=(120, 120, 120), width=2); g.ellipse([x[j] - 6, y[j] - 6, x[j] + 6, y[j] + 6], fill=(220, 90, 0))
yb = TOP + 8 * H + 6
for t in range(50, 260, 25): xx = X0 + (t - 42) * sx; g.line([xx, yb - 4, xx, yb + 4], fill="black"); g.text((xx, yb + 8), str(t), "black", h, anchor="ma")
g.text((X0, yb + 34), "start in REDLOC, seconds. Height = likeness. The dot is the highest point.", "black", h); W.save(HERE + "/redloc-delock.png")
