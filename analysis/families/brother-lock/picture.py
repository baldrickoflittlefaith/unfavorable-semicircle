"""The side-by-side picture for readers.   python3 -I picture.py   (writes brother-lock.png)"""
import sys; from pathlib import Path
import numpy as np; from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H)); import search as S
r = next(l.rstrip("\n").split("\t") for f in sorted((H / "work").glob("main-?.tsv")) for l in open(f) if l.startswith("BROTHER\tLOCK-2022\tparts\tbright")); s, o, cx, cy, piece = float(r[5]), int(r[6]), float(r[7]), float(r[8]), int(r[10].split(":")[1])
W, M = 480, 16; T = 30; F = ImageFont.load_default(17); sheet = Image.new("RGB", (3 * W + 4 * M, 2 * (W + T + M) + M), "white"); d = ImageDraw.Draw(sheet)
grey = lambda a, l: (lambda v: np.clip(v / np.percentile(v, 99.3), 0, 1))(np.sqrt(np.maximum(S.blur(S.small(a, l), 1.2), 0)))
def put(i, j, a, t): x, y = M + i * (W + M), M + j * (W + T + M); d.text((x, y + 2), t, fill="black", font=F); sheet.paste(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert("RGB"), (x, y + T)); return x, y + T
two = lambda a, b: np.stack([a, b, b], -1)
B, K = grey(S.GREY["BROTHER"], W), grey(S.GREY["LOCK-2022"], W)
put(0, 0, B, "BROTHER, grain softened"); put(1, 0, K, "LOCK, as posted in 2022"); put(2, 0, two(B, K), "One over the other: BROTHER red, LOCK blue-green")
z = 1 / s; b = grey(S.GREY["BROTHER"], round(W * z)); k = S.turn(K, o); x0, y0 = round(cx * W * z - W / 2), round(cy * W * z - W / 2)
p = np.pad(b, W)[y0 + W:y0 + 2 * W, x0 + W:x0 + 2 * W]; y, x, h, w = S.pieces(k)[piece]; pos = [put(0, 1, p, "Best fit of any part: BROTHER, enlarged"), put(1, 1, k, "LOCK, turned, mirrored; fits only as a negative"), put(2, 1, two(p, 1 - k), "One over the other, LOCK reversed")]
for px, py in pos: d.rectangle((px + x, py + y, px + x + w, py + y + h), outline=(255, 170, 0), width=3)
sheet.save(H / "brother-lock.png"); print(r)
