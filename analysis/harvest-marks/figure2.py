"""python figure2.py : jalvinsach.png, HARVEST's row 1 over the first rows of JALVINSACH."""
import numpy as np, sys; sys.path.insert(0, "analysis/harvest-marks")
from PIL import Image, ImageDraw, ImageFont
from common import H
c = np.fromfile("viewer/composites/one-offs/jalvinsach.rgb", np.uint8).reshape(-1, 3); m = c.astype(int).mean(1) > 12; w = H > 0
P = [min(range(-25, 26), key=lambda d: m[b * 1000 + d:][:700][w].sum() / max(1, m[b * 1000 + d:][:700].sum())) for b in range(1, 29)]
F = lambda s: ImageFont.truetype("/usr/share/fonts/noto/NotoSans-Regular.ttf", s); X, U, A = 50, 9, 100; im = Image.new("RGB", (1000, 2400), "#0c0c0c"); d = ImageDraw.Draw(im); y = 24
def text(s, z=32, col="#f2f2f2"):
    global y; d.text((X, y), s, font=F(z), fill=col); y += int(z * 1.42)
def part(a, name):
    global y; text(name, 30); text("HARVEST, row 1", 26, "#b8b8b8"); h = np.tile(H, 2)[a:a + A]
    for i in range(A): d.rectangle([X + i * U, y, X + i * U + U - 1, y + 35], fill="#ffffff" if h[i] else "#000000")
    d.rectangle([X - 1, y - 1, X + A * U, y + 36], outline="#5a5a5a"); y += 46; text("JALVINSACH, rows 2 to 29, each moved into place", 26, "#b8b8b8")
    for k, b in enumerate(range(1, 29)):
        for i in range(A):
            v = c[b * 1000 + P[k] + a + i]
            if v.astype(int).mean() > 12: d.rectangle([X + i * U, y, X + i * U + U - 1, y + U - 1], fill=tuple(int(q) for q in v))
        y += U
    d.rectangle([X - 1, y - 28 * U - 1, X + A * U, y], outline="#5a5a5a"); y += 26
text("Dots fall almost only under black marks", 34); y += 8; part(0, "Marks 1 to 100"); part(200, "Marks 201 to 300"); part(700, "Places 701 to 800: marks 1 to 100 again")
im.crop((0, 0, 1000, y)).save("analysis/harvest-marks/jalvinsach.png")
