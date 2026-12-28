"""FOND's 45,600 colours from viewer/composites/series/fond-N.rgb (the average colour of every frame, made by viewer/composites.py)."""
import numpy as np, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
def colours():
    out = []
    for n in range(8):
        f = np.fromfile(ROOT / f"viewer/composites/series/fond-{n}.rgb", np.uint8).reshape(-1, 3).astype(float)
        w = np.maximum(np.ceil(np.arange(len(f)) / 7.5).astype(int) - 1, 0)
        out.append(np.array([np.median(f[w == k][1:] if (w == k).sum() > 3 else f[w == k], 0) for k in range(w.max() + 1)]))
    return np.concatenate(out)
