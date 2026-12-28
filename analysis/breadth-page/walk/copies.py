"""Frames of BREADTH that equal the frame before, by their place among 90.   nice python3 -B analysis/breadth-page/walk/copies.py > analysis/breadth-page/walk/copies.txt"""
import numpy as np
for v in (0, 1):
    Q = np.fromfile(f"viewer/composites/series/breadth-{v}.rgb", np.uint8).reshape(-1, 3).astype(int); d = np.abs(np.diff(Q, axis=0)).max(1); m = len(d) // 90; d = d[:m * 90].reshape(m, 90); a, b = (d == 0).mean(0), (d <= 1).mean(0); s = np.sort(np.argsort(-a)[:15]); o = np.setdiff1d(np.arange(90), s)
    print(f"BREADTH {v}: the 15 highest places, from 0: {(s + 1).tolist()}; equal there {a[s].mean():.3f} ({a[s].min():.3f} to {a[s].max():.3f}), elsewhere {a[o].mean():.3f} (highest {a[o].max():.3f}); within 1 level {b[s].mean():.3f}, elsewhere {b[o].mean():.3f}")
