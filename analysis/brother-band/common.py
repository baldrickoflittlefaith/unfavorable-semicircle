"""Loads BROTHER at its true size. Every script: nice PY -B analysis/brother-band/NAME.py PICTURE, from the project folder.
PICTURE is analysis/brother-texture/brother-exact.png. The runs in leaning-input/ used an array that still held 16 surplus colours."""
import sys, numpy as np
from PIL import Image
A = np.asarray(Image.open(sys.argv[1]).convert("RGB"))[::2, ::2].astype(np.float64); assert A.shape == (512, 512, 3); g = A.max(2); lit = g > 30; OUT = "analysis/brother-band/"
def empty(l, k=8):
    from scipy.ndimage import uniform_filter
    return uniform_filter(l.astype(float), 2 * k + 1, mode="wrap")
