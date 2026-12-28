"""Blender 2.79b: faces of its own starting shapes, in order. sh old.sh OLD WORK prims.py -> WORK/prims.json"""
import bpy, json
O = bpy.ops.mesh; out = {}
def got(): me = bpy.context.object.data; r = dict(f=[list(p.vertices) for p in me.polygons], e=[list(e.vertices) for e in me.edges], v=[[round(x, 3) for x in v.co] for v in me.vertices]); bpy.ops.object.delete(); return r
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
O.primitive_plane_add(); out["plane"] = got(); O.primitive_cube_add(); out["cube"] = got()
for a, b in ((2, 3), (3, 2), (3, 3), (4, 4)): O.primitive_grid_add(x_subdivisions=a, y_subdivisions=b); out["grid %d %d" % (a, b)] = got()
for n in (4, 12, 32):
    for t in ("NGON", "TRIFAN", "NOTHING"): O.primitive_cylinder_add(vertices=n, end_fill_type=t); out["cylinder %d %s" % (n, t)] = got(); O.primitive_circle_add(vertices=n, fill_type=t); out["circle %d %s" % (n, t)] = got()
    O.primitive_cone_add(vertices=n, radius2=.5); out["cone cut %d" % n] = got()
json.dump(dict(version=bpy.app.version_string, lists=out), open("/w/prims.json", "w"))
for k in out:
    if len(out[k]["f"]) < 40: print("LIST", k, out[k]["f"], "| edges", out[k]["e"][:14])
