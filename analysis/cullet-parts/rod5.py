"""Rod: a square, mirrored at one edge by the Mirror modifier, applied, extruded. Blender 2.79b. sh old.sh OLD WORK rod5.py -> WORK/rod5.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
random.seed(6); rod = {}; junk = []
for r in range(400):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for name, move, ax in (("0 (left)", (1, 0, 0), 0), ("1 (front)", (0, 1, 0), 1), ("2 (right)", (-1, 0, 0), 0), ("3 (back)", (0, -1, 0), 1)):
        clear(); O.primitive_plane_add(); edit(); O.select_all(action="SELECT"); bpy.ops.transform.translate(value=move); leave(); apply("MIRROR", use_x=ax == 0, use_y=ax == 1, use_mirror_merge=True); assert len(bpy.context.object.data.vertices) == 6
        edit(); O.select_all(action="SELECT"); O.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, 1))); leave(); rod.setdefault("square mirrored at edge %s, extruded" % name, []).append(faces())
json.dump(rod, open("/w/rod5.json", "w"))
