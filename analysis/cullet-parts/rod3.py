"""Rod: the edge extruded with the E key's own operator. Blender 2.79b. sh old.sh OLD WORK rod3.py -> WORK/rod3.json"""
import sys, json, random; sys.path.insert(0, "/s"); from ops import *
random.seed(6); rod = {}; junk = []
V = [(-2, 0, 0), (0, -2, 0), (2, 0, 0), (0, 2, 0)]
def T(v): return dict(TRANSFORM_OT_translate=dict(value=v))
for r in range(400):
    junk[:] = [bytearray(random.randrange(100, 60000)) for _ in range(random.randrange(200))]
    for i in range(4):
        for how in ("region", "edges"):
            for sv in (0, 1):
                clear(); O.primitive_plane_add(); edit("EDGE"); b = bm(); b.edges.ensure_lookup_table(); b.edges.index_update(); pick(edges=lambda e: e.index == i)
                (O.extrude_region_move if how == "region" else O.extrude_edges_move)(**T(V[i])); O.select_mode(type="FACE")
                if sv: leave(); edit()
                O.select_all(action="SELECT"); O.extrude_region_move(**T((0, 0, 1))); leave(); rod.setdefault("square, edge %d extruded (%s), %sboth faces extruded" % (i, how, "saved, " * sv), []).append(faces())
json.dump(rod, open("/w/rod3.json", "w"))
