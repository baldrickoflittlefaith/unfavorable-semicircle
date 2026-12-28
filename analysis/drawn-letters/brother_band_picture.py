"""BROTHER's undecided band, turned level and enlarged for viewing.   PY -B analysis/drawn-letters/brother_band_picture.py PICTURES.npz"""
import sys, numpy as np
from PIL import Image
z = np.load(sys.argv[1], allow_pickle=False); k = [n for n in z.files if n.split("|")[0] == "BROTHER"][0]; a = z[k]; a = a[0] if a.ndim == 4 else a
print(k, a.shape); h, w = a.shape[:2]
b = np.concatenate([a, a], 1)[330:510, w - 60:w + 130].astype(np.uint8)
im = Image.fromarray(b).resize((b.shape[1] * 5, b.shape[0] * 5), Image.NEAREST); im.save("analysis/drawn-letters/brother-band-as-it-is.png")
L = im.rotate(45, Image.BICUBIC, expand=True); W, H = L.size; c = L.crop((0, int(H * .37), W, int(H * .58)))   # the band runs along the middle
o = Image.new("RGB", (W, c.size[1] * 4 + 30))
for i, x in enumerate((c, c.rotate(180), c.transpose(Image.FLIP_LEFT_RIGHT), c.transpose(Image.FLIP_TOP_BOTTOM))): o.paste(x, (0, i * (c.size[1] + 10)))
o.save("analysis/drawn-letters/brother-band-level.png"); L.save("analysis/drawn-letters/brother-band-around.png")
