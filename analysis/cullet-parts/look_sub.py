"""How Blender 2.79b's Subdivide tool and other cuts list a square and a cube. sh old.sh OLD WORK look_sub.py"""
import sys; sys.path.insert(0, "/s"); from ops import *; from mathutils import Vector
def nm(F): r = {}; return [[r.setdefault(x, len(r)) for x in f] for f in F]
for k, add in (("square", O.primitive_plane_add), ("cube", O.primitive_cube_add)):
    clear(); add(); edit(); O.select_all(action="SELECT"); O.subdivide(number_cuts=1); leave(); print("LIST", k, "subdivide tool", faces()); print("   at", [[round(x, 1) for x in p.center] for p in bpy.context.object.data.polygons])
    clear(); add(); apply("SUBSURF", levels=1, subdivision_type="SIMPLE"); print("LIST", k, "modifier", faces())
    for a in range(3):
        for s in (1, -1):
            for w in ("clear", "keep"):
                clear(); add(); edit(); O.select_all(action="SELECT"); n = [0, 0, 0]; n[a] = s; O.bisect(plane_co=(0, 0, 0), plane_no=n, clear_inner=w == "clear", use_fill=False); leave(); print("LIST", k, "bisect", a, s, w, nm(faces()))
for i in range(4):
    clear(); O.primitive_plane_add(); edit("EDGE"); b = bm(); b.edges.ensure_lookup_table(); e0 = b.edges[i]; pick(edges=lambda e: e.index == i); O.extrude_edges_move(TRANSFORM_OT_translate=dict(value=(3, 1, 0))); leave(); print("LIST square, edge", i, "extruded", nm(faces()))
