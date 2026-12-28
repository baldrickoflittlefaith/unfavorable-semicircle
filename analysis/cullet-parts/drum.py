"""Candidates for the drum, by the editor's own tools in Blender 2.79b. sh old.sh OLD WORK drum.py -> WORK/drum.json"""
import sys, json; sys.path.insert(0, "/s"); from ops import *
out = {}
def keep(n):
    if bpy.context.object.mode != "OBJECT": leave()
    out[n] = faces()
lid = lambda s: (lambda f: len(f.verts) == 32 and f.calc_center_median().z * s > 0)
def start(n):
    clear(); (O.primitive_cylinder_add if n == "cylinder" else O.primitive_cone_add)(vertices=32, **({} if n == "cylinder" else dict(radius2=.5)))
for st in ("cylinder", "cone cut"):
    for s in (1, -1):
        w = "%s, %s lid" % (st, "top" if s > 0 else "bottom")
        for clamp in (False, True):
            for lo in (False, True): start(st); edit(); pick(faces=lid(s)); O.bevel(offset=.2, segments=3, clamp_overlap=clamp, loop_slide=lo); keep("%s: bevel 3%s%s" % (w, ", clamp" * clamp, ", loop slide" * lo))
        for a, b in ((1, 2), (2, 1), (1, 1)):
            start(st); edit(); pick(faces=lid(s)); O.bevel(offset=.2, segments=a); pick(faces=lid(s)); O.bevel(offset=.05, segments=b); keep("%s: bevel %d then %d" % (w, a, b))
        start(st); edit(); pick(faces=lid(s)); O.bevel(offset=.2, segments=2); pick(faces=lid(s)); O.inset(thickness=.1); keep("%s: bevel 2, inset" % w)
        for q in ("EEE", "III", "EIE", "IEI", "EEI", "IIE", "EII", "IEE"):
            for sv in (0, 1):
                start(st); edit()
                for c in q:
                    pick(faces=lid(s)); (O.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, .3 * s))) if c == "E" else O.inset(thickness=.1))
                    if sv: leave(); edit()
                keep("%s: %s%s" % (w, q, ", saved between" * sv))
        start(st); o = bpy.context.object; g = o.vertex_groups.new("g"); g.add([v.index for v in o.data.vertices if v.co.z * s > 0], 1, "REPLACE"); apply("BEVEL", width=.2, segments=3, limit_method="VGROUP", vertex_group="g"); keep("%s: bevel modifier 3" % w)
    start(st); edit(); b = bm(); bmesh.ops.subdivide_edges(b, edges=[e for e in b.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1], cuts=3, quad_corner_type=1, use_grid_fill=True, use_only_quads=True); bmesh.update_edit_mesh(bpy.context.object.data); keep("%s: loop cut 3" % st)
    start(st); edit("EDGE"); pick(edges=lambda e: abs(e.verts[0].co.z - e.verts[1].co.z) > 1); O.subdivide_edgering(number_cuts=3); keep("%s: subdivide edge ring 3" % st)
for fill in ("NGON", "NOTHING"):
    clear(); O.primitive_circle_add(vertices=32, fill_type=fill); edit("EDGE"); O.primitive_circle_add(vertices=32, fill_type=fill, location=(0, 0, 2)); O.select_all(action="SELECT"); O.bridge_edge_loops(number_cuts=3)
    if fill == "NOTHING": O.select_all(action="SELECT"); O.fill_holes(sides=0) 
    keep("two circles %s bridged, cuts 3" % fill)
json.dump(out, open("/w/drum.json", "w")); print("CANDIDATES", len(out))
