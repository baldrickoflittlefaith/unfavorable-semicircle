"""Separate the two pictures laced together in HARVEST's top left: every second row, columns floor(j*15/7 + 1.55) belong to layer 2.
Usage: makegallery_layers.py harvest.rgb OUT.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pic import *
h = load([sys.argv[1]]).reshape(700, 750, 3); c = np.floor(np.arange(400) * 15 / 7 + 1.55).astype(int); c = c[c < 400]
def med(im, k=3):
    p = np.pad(im, ((k // 2,) * 2, (k // 2,) * 2, (0, 0)), mode="edge"); m = np.median(np.lib.stride_tricks.sliding_window_view(p, (k, k), axis=(0, 1)), axis=(-1, -2))
    return np.asarray(Image.fromarray(np.clip(np.stack([blur(m[..., i], .7) for i in range(3)], -1), 0, 255).astype(np.uint8)).resize((760, 644), Image.LANCZOS))
save(np.concatenate([med(h[2:322:2, :400:2]), med(h[1:322:2][:, c])], 1) / 255, sys.argv[2])
