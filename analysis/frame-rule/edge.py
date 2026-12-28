"""The right edge of CLEAN in three placements. nice PYTHON -B analysis/frame-rule/edge.py   (writes clean-edge.png)"""
from core import *
from PIL import ImageDraw, ImageFont
X = [rd(f"series/clean-{i}")[1:] for i in range(8)]; Y = [rd(f"series/clean-{i}") for i in range(8)]; z = 7; f = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf", 19)
def lay(xs, k): return np.concatenate([(lambda g, h: g[np.maximum.accumulate(np.where(h, 0, np.arange(len(g))))])(g, np.isnan(g[:, 0])) for g in [(lambda g: (g.__setitem__(k[k < 32768], x[k < 32768]), g)[1])(np.full((32768, 3), np.nan, np.float32)) for x in xs]]).reshape(512, 512, 3)
n = len(X[0]); P = [("Until now", "floor((n + 0.5) × 31 / 30)", lay(Y, np.floor((np.arange(n + 1) + .5) * 31 / 30).astype(int))), ("ffmpeg of today", "limit 2.068 frames", lay(X, place(n, "31", cell_of(NEW("31"), "31")))), ("ffmpeg 2.8 to 3.4", "limit 2.1 frames", lay(X, place(n, "31", cell_of(OLD, "31"))))]
im = Image.new("RGB", (3 * 330 + 30, 128 * z + 82), (12, 12, 12)); d = ImageDraw.Draw(im)
for i, (t, s, g) in enumerate(P): x = 20 + i * 330; d.text((x, 8), t, font=f, fill=(230, 230, 230)); d.text((x, 36), s, font=f, fill=(170, 170, 170)); im.paste(Image.fromarray(np.clip(np.nan_to_num(g[:128, 472:]), 0, 255).astype(np.uint8)).resize((40 * z, 128 * z), 0), (x, 68)); d.rectangle((x - 1, 67, x + 40 * z, 68 + 128 * z), outline=(90, 90, 90))
im.save("analysis/frame-rule/clean-edge.png")
