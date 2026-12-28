"""A square in quarters extruded three times, Blender 2.79b. sh old.sh OLD WORK hollow.py -> WORK/hollow.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
random.seed(3); out = {}; junk = []
def tool(): O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); O.subdivide(number_cuts=1); leave()
M = {"square in quarters (modifier)": lambda: (O.primitive_plane_add(), apply("SUBSURF", levels=1)), "square in quarters (Subdivide tool)": tool, "grid 3x3": lambda: O.primitive_grid_add(x_subdivisions=3, y_subdivisions=3)}
def cube(k): O.primitive_cube_add(); apply("SUBSURF", levels=1); edit(); pick(faces=lambda f: f.index // 4 != k); O.delete(type="FACE"); leave()
for k in range(6): M["cube subdivided once, side %d kept" % k] = lambda k=k: cube(k)
for r in range(100):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for k in M: clear(); M[k](); edit(); O.select_all(action="SELECT"); [O.extrude_region_move() for _ in range(3)]; leave(); out.setdefault(k, []).append(faces())
json.dump(out, open("/w/hollow.json", "w"))
