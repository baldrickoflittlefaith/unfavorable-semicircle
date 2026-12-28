"""BROTHER in its exact order of pixels, laid out 511 wide. Needs brother-exact.npy, which fix.py writes.  python3 -B analysis/leaning/draw_511.py"""
import numpy as np
from PIL import Image
f = np.load("analysis/leaning/brother-exact.npy").reshape(-1, 3); h = len(f) // 511
b = np.clip(f[:h * 511].reshape(h, 511, 3) * (1.6 if f.max() <= 170 else 1), 0, 255).astype("uint8")
Image.fromarray(b).resize((1022, h * 2), 0).save("analysis/leaning/brother-511.png", optimize=True)
