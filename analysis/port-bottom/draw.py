"""Draws rows 324 to 331, columns 0 to 69 of PORT enlarged.   python3 draw.py PORT.npy bottom-rows.png"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
p = np.load(sys.argv[1]); B, L, T = 20, 84, 150; r0, n = 324, 70; H = 332 - r0; K = 40
ttf = lambda s: ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", "DejaVu Sans"], capture_output=True, text=True).stdout, s)
im = Image.new("RGB", (L + n * B + 16, T + H * K + 104), "#0c0c0c"); d = ImageDraw.Draw(im); f = ttf(26); g = "#d8d8d8"
d.text((L, 10), "PORT, rows 324 to 331, columns 0 to 69", fill="#ffffff", font=ttf(30))
d.text((L, 52), "Orange: the nine columns broken in row 331", fill="#ffa040", font=f)
for r in range(H):
    for c in range(n): d.rectangle([L + c * B, T + r * K, L + c * B + B - 2, T + r * K + K - 2], fill=tuple(int(v) for v in p[r0 + r, c]))
    d.text((L - 10, T + r * K + K // 2), str(r0 + r), fill=g, font=f, anchor="rm")
for i, c in enumerate([1, 15, 19, 33, 37, 42, 46, 56, 59, 62]):
    x = L + c * B + B // 2 - 1; col = "#8ab4ff" if c == 33 else "#ffa040"
    lx = x + {59: 0, 56: -8, 62: 8}.get(c, 0); d.line([x, T - 14, x, T - 4], fill=col, width=3); d.text((lx, T - 18), str(c), fill=col, font=f, anchor="mb")
    if c != 33: d.line([x, T + H * K + 2, x, T + H * K + 14], fill=col, width=3)
d.text((L, T + H * K + 24), "Columns are numbered from 0. Blue: column 33 is broken", fill=g, font=f)
d.text((L, T + H * K + 58), "in rows 327 to 330 only. The strip ends at column 63.", fill=g, font=f)
im.save(sys.argv[2])
