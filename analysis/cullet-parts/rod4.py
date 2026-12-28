"""Rod: half of a square subdivided by the modifier, extruded. Blender 2.79b. sh old.sh OLD WORK rod4.py -> WORK/rod4.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
random.seed(6); rod = {}; junk = []
for r in range(200):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for st in ("square", "cube"):
        for pr in ((0, 1), (1, 2), (2, 3), (0, 3)):
            for f in (range(6) if st == "cube" else (0,)):
                if st == "cube" and r > 40: continue
                for sv in (0, 1):
                    clear(); (O.primitive_plane_add if st == "square" else O.primitive_cube_add)(); apply("SUBSURF", levels=1); edit(); want = {4 * f + p for p in pr}; pick(faces=lambda x: x.index not in want); O.delete(type="FACE")
                    if sv: leave(); edit()
                    O.select_all(action="SELECT"); O.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, 1))); leave(); rod.setdefault("%s subdivided once, face %d, quarters %d %d kept, %sextruded" % (st, f, pr[0], pr[1], "saved, " * sv), []).append(faces())
json.dump(rod, open("/w/rod4.json", "w"))
