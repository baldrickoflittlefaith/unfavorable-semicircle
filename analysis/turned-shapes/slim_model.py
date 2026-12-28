"""The turnable model of SLIM 0 and SLIM 3 on SLIM's page.   python slim_model.py"""
import sys; sys.path[:0] = ["tools"]
import numpy as np
from model import save, points
raw = lambda n: np.fromfile(f"viewer/composites/series/slim-{n}.rgb", np.uint8).reshape(-1, 3).astype(float)
A, B = raw(0), raw(3)[5850:]; A = A[:len(B)]; a, b = A - A.mean(0), B - B.mean(0)
u, s, vt = np.linalg.svd(b.T @ a); back = b @ (u @ vt)
parts = {"The two averaged": (a + back) / 2, "SLIM 0": a, "SLIM 3, turned back": back}; reach = max(np.abs(p).max() for p in parts.values())
save("analysis/turned-shapes/slim-averaged.model.json", "SLIM 0 and SLIM 3, averaged", [points(n, (p / reach + 1) * 127.5, c, hidden=n != "The two averaged") for (n, p), c in zip(parts.items(), ("#e8622a", "#a5a5a0", "#338ced"))])
