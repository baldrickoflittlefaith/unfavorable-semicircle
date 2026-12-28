"""The directions from which a flat sheet of colours is seen edge-on and face-on, for the named buttons of the 3D views.
nice python3 -B analysis/three-d-figures/flat_views.py > analysis/three-d-figures/flat_views.txt      from the project folder
The flat direction is the one in which the points spread least (principal components of the different colours, each counted once). In the viewer the direction towards the reader at turn y and tilt p is
(-cos p sin y, sin p, cos p cos y) in red, green, blue. A sheet is edge-on when that direction lies in it, face-on when it is the flat direction. Thin is the spread along the flat direction, wide along the widest, in levels."""
import glob, numpy as np
C = "viewer/composites/"; near = lambda y, p: np.array([-np.cos(p) * np.sin(y), np.sin(p), np.cos(p) * np.cos(y)])
def flat(files, least=0):
    P = np.unique(np.concatenate([np.unique(np.fromfile(f, np.uint8).reshape(-1, 3), axis=0) for f in files]), axis=0).astype(float); P = P[P.max(1) >= least]; q = P - np.median(P, 0)
    for _ in range(5): s = np.linalg.svd(q - q.mean(0), full_matrices=False); n = s[2][2]; d = np.abs((q - q.mean(0)) @ n); q = q[d <= np.percentile(d, 98)]      # the farthest 2% are dots and errors of the video
    c = (q - q.mean(0)) @ s[2].T; return n * np.sign(n @ np.ones(3) or 1), c.std(0)
def show(name, files, views, least=0):
    n, s = flat(files, least); y = np.arctan2(n[2], n[0]); y = (y + np.pi / 2) % np.pi - np.pi / 2; f = n if n[2] >= 0 else -n; p = np.arcsin(f[1]); fy = np.arctan2(-f[0], f[2])
    print(f"{name}: flat direction in red, green, blue {n.round(3).tolist()}; spread wide {s[0]:.1f}, middle {s[1]:.1f}, thin {s[2]:.2f}\n  edge-on without tilt: @{y:.2f},0    face-on: @{fy:.2f},{p:.2f}")
    for t, a, b in views: g = np.degrees(np.arcsin(min(1, abs(near(a, b) @ n)))); print(f"  button {t!r} @{a},{b}: the line of sight is {g:.1f} degrees out of the sheet (0 is edge-on, 90 is face-on)")
one = lambda k: [C + k + ".rgb"]
show("MOTH", sorted(glob.glob(C + "series/moth-*.rgb")), [("Edge-on", 1.2, 0)]); show("AZO 0", one("one-offs/azo-0"), [("Facing the sheet", 0, 1.57), ("Edge-on", 0, 0)]); show("NEO", one("one-offs/neo"), [])
show("RUN", one("one-offs/run"), [("From the side", 2.36, .96), ("From the end", 2.36, -.615)]); show("574016", one("one-offs/574016"), [("Arrow", 2.36, .96)])
