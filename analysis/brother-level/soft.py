"""The level picture softened (each dot spread over about 1.2 pixels) and brightened, for viewing. No outline is filled.   PY -B analysis/brother-level/soft.py"""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as g
a = np.asarray(Image.open("analysis/brother-level/level-proven-turned-90.png").convert("RGB")).astype(float)
s = np.stack([g(a[..., c], 5) for c in range(3)], -1)[::2, ::2]; s = np.clip(s / np.percentile(s, 99.5), 0, 1) ** .6
Image.fromarray((s * 255).astype(np.uint8)).save("analysis/brother-level/level-soft.png")
