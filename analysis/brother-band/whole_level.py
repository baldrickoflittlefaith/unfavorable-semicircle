"""BROTHER laid beside itself (its edges join) and turned by 45 degrees, both ways up.   PY -B analysis/brother-band/whole_level.py"""
import numpy as np
from PIL import Image
a = np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB"))[::2, ::2]; print(a.shape)
t = Image.fromarray(np.tile(a, (3, 3, 1))); t = t.resize((t.size[0] * 2, t.size[1] * 2), Image.NEAREST)
r = t.rotate(45, Image.BICUBIC); c = r.size[0] // 2; h = 724
r.crop((c - h, c - h, c + h, c + h)).save("analysis/brother-band/whole-level.png")
