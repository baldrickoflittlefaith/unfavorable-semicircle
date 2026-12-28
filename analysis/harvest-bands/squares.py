"""The whole squares of the dark bands: place and height. See CHECKS.txt"""
import numpy as np
def pixels():
    raw = np.fromfile("viewer/composites/one-offs/harvest.rgb", np.uint8).reshape(700, 750, 3); return raw[:, [c for c in range(750) if c % 15 != 8]].astype(float)
def squares():
    "row (0 = row 630), number in the row, mean red, green, blue; the pixels of stray bright dots are cut to blue 16"
    p = pixels()[629:699].copy(); p[..., 2] = np.minimum(p[..., 2], 16); out = []
    for r in range(70):
        a = -r % 6; n = (700 - a) // 6; q = p[r, a:a + 6 * n].reshape(n, 6, 3).mean(1); out.append(np.c_[np.full(n, r), np.arange(n), q])
    return np.concatenate(out)
