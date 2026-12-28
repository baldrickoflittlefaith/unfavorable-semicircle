"""The sampled clips with the most pixels under black or over white: middle frame as shown (above) and hidden levels (below, full = 8). python3 analysis/under-black/clips.py SCANFOLDER . OUT.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table import rows, load
from under import frames
from draw import hid, pic
F = ImageFont.load_default(size=12); L = []
for r in rows:
    if r[0].startswith(("season", "Twitter,", "BRILL")) and "single" not in r[0]: z = load(sys.argv[1], r); L.append((r[0], z["lo_count"].mean() + z["hi_count"].mean(), r[3]))
G = sorted({g for g, c, _ in L if c > .001}); W = Image.new("RGB", (150 + 8 * 104, 212 * len(G)), (12, 12, 12)); d = ImageDraw.Draw(W)
for i, g in enumerate(G):
    q = sorted([x for x in L if x[0] == g and x[1] > .001], key=lambda x: -x[1]); d.text((4, i * 212 + 8), f"{g}\n{len(q)} of {sum(x[0] == g for x in L)} clips\nover 0.1%", fill=(225, 225, 225), font=F)
    for j, (_, c, p) in enumerate(q[:8]):
        Y = np.concatenate([y for y, _, _ in frames(p)]); y = Y[len(Y) // 2]; W.paste(pic(np.clip((y.astype(float) - 16) * 255 / 219, 0, 255), 100), (150 + j * 104, i * 212)); W.paste(pic(hid(y, 8), 100), (150 + j * 104, i * 212 + 102))
    v = [x for x in q[:8]]; print(g, len(q), "largest %", [round(100 * x[1], 1) for x in v])
W.save(sys.argv[3])
