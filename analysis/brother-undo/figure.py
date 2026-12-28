"""Hidden pixels before, as called, and as they were: a made picture and BROTHER.   python -B analysis/brother-undo/figure.py   (the made picture is not sent through the video here)"""
import sys; sys.path[:0] = ["analysis/brother-undo", "analysis/brother-corner"]
from brother import *; from plant import made
from PIL import ImageDraw, ImageFont
W, K = 64, 6; S = slice(186, 186 + W); font = lambda s: ImageFont.truetype("DejaVuSans.ttf", s); im = Image.new("RGB", (3 * W * K + 80, 2 * W * K + 240), "#0c0c0c"); d = ImageDraw.Draw(im); tone = np.array([0, 64, 124, 218])
o, n, _, _ = made(1)
for r, (new, old, name) in enumerate(((n, o, "Made picture, blurred: 97% right"), (NEW, OLD, "BROTHER: 30% right"))):
    c = undo(new, old, TWO, ONE)[0]; q = np.zeros((N, N)); q[ONE] = tone[c]; y = 140 + r * (W * K + 80); d.text((im.width / 2, y - 32), name, font=font(36), fill="#f2f2f2", anchor="mm")
    for k, a in enumerate((new, q, tone[state(old)])): im.paste(Image.fromarray(np.repeat(np.repeat(np.clip(a[S, S], 0, 255).astype(np.uint8), K, 0), K, 1)), (20 + k * (W * K + 20), y))
for k, t in enumerate(("Changed", "Undone by rule", "Older state")): d.text((20 + k * (W * K + 20) + W * K / 2, 40), t, font=font(40), fill="#f2f2f2", anchor="mm")
im.save("analysis/brother-undo/undone.png", optimize=True)
