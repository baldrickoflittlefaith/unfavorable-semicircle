"""whole_panel.py : the bottom right panel of GOLDEN with the 93 rows of the strip that continue it. Bright dots only (one colour 200 or more), so DUAL's dark dots are left out. Three times enlarged. Nothing is filled in."""
import sys, numpy as np; sys.path.insert(0, "analysis/moved-rows")
from PIL import Image, ImageDraw, ImageFont
from pictures import load
g = load()["GOLDEN"]; p = np.clip(g[385:769, 385:769], 0, 255).astype(np.uint8).copy(); p[p.max(2) < 200] = 12; print(p.shape)
im = Image.fromarray(p).resize((1152, 1152), Image.NEAREST); o = Image.new("RGB", (1200, 1152), (12, 12, 12)); o.paste(im, (24, 0)); d = ImageDraw.Draw(o); y = (675-385)*3
for x in (0, 1180): d.rectangle((x, y-2, x+20, y+2), fill=(255, 255, 255))
o.save("analysis/golden-strip/fig-bottom-right-whole.png")
