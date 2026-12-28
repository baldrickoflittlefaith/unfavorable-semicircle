"""Where are STEM's lone dots, far outside the shape?  nice python3 -B analysis/stem-size/outliers.py > analysis/stem-size/outliers.txt"""
import numpy as np
P = np.fromfile("viewer/composites/one-offs/stem.rgb", np.uint8).reshape(-1, 3).astype(int); m = np.median(P, 0); far = np.flatnonzero(np.abs(P - m).max(1) > 30)
print("middle", m, "frames over 30 levels from it:", len(far)); runs = np.split(far, np.flatnonzero(np.diff(far) > 1) + 1) if len(far) else []
for r in runs[:80]: print("frames %d to %d" % (r[0], r[-1]), [tuple(int(v) for v in c) for c in dict.fromkeys(map(tuple, P[r]))][:12])
print("first 48 frames, one in six:", P[3:48:6].tolist())
