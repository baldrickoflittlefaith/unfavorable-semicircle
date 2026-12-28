"""dark.py IN OUT: turn a chart with a light background into the wiki's dark one (#0c0c0c); brightness is reversed, hues are kept.
   python3 analysis/text-pages/dark.py analysis/fond-left/repeat.png analysis/text-pages/fond-left-repeat.png"""
import sys, numpy as np
from PIL import Image
p = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); hi, lo = p.max(2, keepdims=True), p.min(2, keepdims=True)
q = p + 255 - hi - lo; q = 12 + (q - q[0, 0]) * (243 / (255 - q[0, 0]))
Image.fromarray(q.clip(12, 255).round().astype("uint8")).save(sys.argv[2], optimize=True)
