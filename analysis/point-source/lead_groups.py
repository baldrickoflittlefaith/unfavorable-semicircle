"""Do other shapes have POINT's groups, a jump after every 4th or 16th face, as a subdivided list has? Median step from face j to j+1, by j mod p, for each part of STEM (averaged squares).  python lead_groups.py"""
import numpy as np
S = np.load("analysis/turned-shapes/stem-squares.npy")[:, :3] / 100.; print("STEM squares", len(S)); d = np.linalg.norm(np.diff(S, axis=0), axis=1)
for a in range(0, len(d) - 2000, 2000):
    out = []
    for p in (3, 4, 5, 7, 15, 16, 17):
        m = np.array([np.nanmedian(d[a:a + 2000][i::p]) for i in range(p)]); out.append(f"{p}: {np.nanmax(m) / np.nanmedian(m):.2f}")
    print(f"squares {a:6d} to {a + 2000:6d}   largest place against the middle one, by group length   " + "   ".join(out))
