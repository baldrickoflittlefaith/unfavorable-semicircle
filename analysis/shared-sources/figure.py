"The two pictures of four woven panels, one above the other, colours as they are.   nice PY -B analysis/shared-sources/figure.py"
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Z = np.load("analysis/shared-sources/set.npz"); W, G = 288, 14; K = ["GOLDEN top left", "GOLDEN bottom left", "GOLDEN bottom right", "HARVEST top left"]; C = Image.new("RGB", (4 * (W + G) + G, 640), (12, 12, 12)); d = ImageDraw.Draw(C); f = ImageFont.load_default(17)
for i, k in enumerate(K):
    x = G + i * (W + G); b = Z[k + ", second"]; a = Z[k + ", first"]; y0 = 1 if k[0] == "H" else 0     # one pixel in four of the first picture, the one up and left of the second's, so that both have the same number of pixels
    a = a[(0 if (a[1::2, 1::2] < 0).all() else 1)::2, ::2][:b.shape[0], :b.shape[1]]; assert (a >= 0).all(); h = round(W * b.shape[0] / b.shape[1])
    d.text((x, 8), k, fill=(230, 230, 230), font=f)
    for n, (t, q, y) in enumerate((("first picture", a, 34), ("second picture", b, 338))): d.text((x, y), t, fill=(168, 168, 168), font=f); C.paste(Image.fromarray(q.astype(np.uint8)).resize((W, h), 0), (x, y + 26))
C.save("analysis/shared-sources/woven-same.png"); print(C.size)
