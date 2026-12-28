"""S2: the Screw modifier with all its defaults, and the editor's Spin, on three meshes made by us. Runs in Blender 2.79b (old.sh OLD WORK screw.py) and in bpy 4.2.23 (python screw.py, in WORK)."""
import bpy, math
C = bpy.context; old = bpy.app.version < (2, 80, 0)
def link(me): o = bpy.data.objects.new("o", me); (C.scene.objects if old else C.collection.objects).link(o); return o
E = bpy.data.meshes.new("edges"); E.from_pydata([(1, 0, 0), (2, 0, .5), (0, 1.5, 1), (.3, 1, 2), (-1, -1, 0), (-2, -1, 1)], [(3, 2), (0, 1), (5, 4)], [])
K = bpy.data.meshes.new("cube"); K.from_pydata([(-1, -1, -1), (-1, -1, 1), (-1, 1, -1), (-1, 1, 1), (1, -1, -1), (1, -1, 1), (1, 1, -1), (1, 1, 1)], [], [(0, 1, 3, 2), (2, 3, 7, 6), (6, 7, 5, 4), (4, 5, 1, 0), (2, 6, 4, 0), (7, 3, 1, 5)])
import bmesh
b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, **({"diameter": 1.} if old else {"radius": 1.})); B = bpy.data.meshes.new("ball"); b.to_mesh(B)
for me in (E, K, B):
    o = link(me); m = o.modifiers.new("m", "SCREW")
    if me is E: print("RESULT", bpy.app.version_string, "Screw defaults: axis", m.axis, "steps", m.steps, "render steps", m.render_steps, "angle %.1f" % math.degrees(m.angle), "screw", m.screw_offset, "iterations", m.iterations)
    if old: C.scene.update(); r = o.to_mesh(C.scene, True, "PREVIEW")
    else: r = bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()))
    V = [v.co for v in r.vertices]; F = [tuple(p.vertices) for p in r.polygons]; ed = [tuple(e.vertices) for e in me.edges]; n = len(me.vertices); print("RESULT", me.name, len(ed), "edges,", len(F), "faces =", len(F) / len(ed), "an edge")
    # which edge and step does each face belong to, and which end is each corner?
    good = 0; kinds = {}
    for i, f in enumerate(F):
        e = ed[i // 16]; st = i % 16; w = []
        for c in f:
            v = c % n; s = c // n; k = "a" if v == e[0] else "b" if v == e[1] else "?"; w.append(k + str((s - st) % 16))
        kinds[tuple(w)] = kinds.get(tuple(w), 0) + 1
    print("RESULT   corners as end (a, b of the edge) and step from the face's own:", kinds)
    a = V[1]; q = V[1 + n]; print("RESULT   one step turns corner 1 by %.1f degrees about Z (seen from +Z, + = X towards Y)" % ((math.degrees(math.atan2(q.y, q.x) - math.atan2(a.y, a.x)) + 180) % 360 - 180))
    if me is E: print("RESULT   first faces:", [[tuple(round(x, 2) for x in V[c]) for c in f] for f in F[:2]])
