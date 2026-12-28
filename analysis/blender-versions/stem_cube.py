"""Which list of a cube's six faces does the half cube in STEM's ball follow, that of Blender 2.74 to 2.77a or that of 2.78 and later? Its first 192 squares are the cube's own faces, before any thickening.
  PYTHON -B analysis/blender-versions/stem_cube.py > analysis/blender-versions/stem_cube.txt      (from the project folder; needs numpy)"""
import sys; sys.path[:0] = ["analysis/stem-blender"]; from shapes import *; from data import *
CUBES = {"2.78 and later": CUBE, "2.74 to 2.77a": (CUBE[0], [[1, 3, 2, 0], [3, 7, 6, 2], [7, 5, 4, 6], [5, 1, 0, 4], [0, 2, 6, 4], [5, 7, 3, 1]])}   # tables of bmo_primitive.c, as in analysis/breadth-steps/old_cube.py
assert all({frozenset(f) for f in c[1]} == {frozenset(f) for f in CUBE[1]} for c in CUBES.values())
m0, noise, X = local(rounds().mean(2), 25727, 192); spread = float(np.sqrt(((m0 - m0.mean(0)) ** 2).sum(1).mean()))
print(f"STEM, squares 25,727 to 25,918, {len(X)} rounds averaged: noise {noise:.3f} levels, spread {spread:.2f}")
for name, c in CUBES.items():
    q = subdivide(*c, 3); r = []
    for a in range(3):
        for s in (-1, 1):
            h = q[q[:, :, a].mean(1) * s > 0].mean(1); assert len(h) == 192; f, d = turn(m0, h); e = float(np.sqrt(((f(h) - m0) ** 2).sum(1).mean())); r.append((e, "xyz"[a] + "-+"[s > 0], bool(d["mirror"])))
    for e, k, mir in sorted(r): print(f"  cube of {name}, half {k}: miss {e:.3f} = {e / noise:.2f} x noise, explained {1 - (e / spread) ** 2:.3f}{', mirrored' if mir else ''}")
