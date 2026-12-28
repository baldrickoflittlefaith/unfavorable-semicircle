"""broad-dog-luna.png: the community's cut-outs beside the untouched pixels of BROAD.   PY -B analysis/drawn-letters/figure.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B = np.load("analysis/shared-sources/set.npz")["BROAD"]; F = ImageFont.load_default(17); K = 18; im = Image.new("RGB", (1180, 760), (12, 12, 12)); d = ImageDraw.Draw(im)
def part(y0, y1, x0, x1, box, at):
    q = Image.fromarray(np.clip(B[y0:y1, x0:x1], 0, 255).astype(np.uint8)).resize(((x1 - x0) * K, (y1 - y0) * K), 0); im.paste(q, at); a, b, c, e = box; d.rectangle((at[0] + (c - x0) * K - 2, at[1] + (a - y0) * K - 2, at[0] + (e - x0) * K + 1, at[1] + (b - y0) * K + 1), outline=(255, 150, 40), width=2)
def cut(n, w, at): q = Image.open(f"sources/community-wiki/docs/broad_{n}.png").convert("RGB"); im.paste(q.resize((w * K, round(q.height * w * K / q.width)), 0), at)
T = lambda x, y, s: d.text((x, y), s, fill=(230, 230, 230), font=F)
T(20, 12, 'The cut-out called "DOG"'); cut("dog", 7, (20, 42)); T(400, 12, "BROAD, rows 174 to 188, columns 257 to 283, untouched. Orange: the four rows used"); part(173, 188, 256, 283, (176, 186, 266, 273), (400, 42))
T(20, 372, 'The cut-out called "LUNA"'); cut("luna", 15, (20, 402)); T(400, 372, "BROAD, rows 82 to 99, columns 257 to 283, untouched"); part(81, 99, 256, 283, (84, 90, 263, 278), (400, 402)); im.save("analysis/drawn-letters/broad-dog-luna.png")
