"""G of CHECKS.txt: at which frame do the rows of FEND's first chart begin?   nice PYTHON -B analysis/first-frames/fend_start.py > analysis/first-frames/fend_start.txt"""
import numpy as np
x = np.concatenate([np.fromfile(f"viewer/composites/series/fend-{k}.rgb", np.uint8).reshape(-1, 3)[:50000].astype(float) for k in range(20)]); d = np.abs(np.diff(x, axis=0)).max(1)
b = np.flatnonzero(d[:29403] > 100); print("steps over 100 levels in chart 1, after frames", b[:14].tolist(), "| by (frame + 1) mod 297:", dict(zip(*[v.tolist() for v in np.unique((b + 1) % 297, return_counts=True)])))
print("first 13 colours", x[:13].astype(int).tolist()); print("frames 294 to 303", x[294:304].astype(int).tolist()); print("chart 2, frames 29,400 to 29,406", x[29400:29407].astype(int).tolist())
for k in range(20): r = np.fromfile(f"viewer/composites/series/fend-{k}.rgb", np.uint8).reshape(-1, 3).astype(int); print(f"FEND {k}: last 5 frames {r[-5:].tolist()} | first 3 {r[:3].tolist()}")
