"""F1: start shapes and which corners / faces Select Random of 2.79b takes.   old.sh OLD WORK masks.py   -> masks.npz"""
import bpy, bmesh, numpy as np
C = bpy.context; D = bpy.data; X = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; out = {}
for o in list(D.objects): D.objects.remove(o, True)
def typed(f): b = bmesh.new(); v = [b.verts.new(p) for p in X]; [b.faces.new([v[int(c)] for c in q]) for q in f]; b.normal_update(); m = D.meshes.new("c"); b.to_mesh(m); o = D.objects.new("o", m); C.scene.objects.link(o); C.scene.objects.active = o; o.select = True; return o
def sub(o, l): s = o.modifiers.new("s", "SUBSURF"); s.levels = l; bpy.ops.object.modifier_apply(modifier="s"); return o
OLD = ["1320", "3762", "7546", "5104", "0264", "5731"]; NEW = ["0132", "2376", "6754", "4510", "2640", "7315"]
def add(f, **k): f(**k); return C.object
P = bpy.ops.mesh; S = {}
for l in (2, 3, 4): S["cube77 x%d" % l] = lambda l=l: sub(typed(OLD), l); S["cube78 x%d" % l] = lambda l=l: sub(typed(NEW), l)
S["uv 32 16"] = lambda: add(P.primitive_uv_sphere_add)
for l in (2, 3, 4): S["ico %d" % l] = lambda l=l: add(P.primitive_ico_sphere_add, subdivisions=l)
S["suzanne"] = lambda: add(P.primitive_monkey_add)
for nm, f in S.items():
    o = f(); me = o.data; out[nm + "|v"] = np.array([v.co for v in me.vertices]); out[nm + "|f"] = np.array([p.center for p in me.polygons])
    for md, el in (("v", "vertices"), ("f", "polygons")):
        C.tool_settings.mesh_select_mode = (md == "v", False, md == "f"); A = np.zeros((9, 101, len(getattr(me, el))), bool)
        for a in range(9):
            for sd in range(101): bpy.ops.object.mode_set(mode="EDIT"); P.select_all(action="DESELECT"); P.select_random(percent=10. * (a + 1), seed=sd); bpy.ops.object.mode_set(mode="OBJECT"); w = np.zeros(A.shape[2], bool); getattr(me, el).foreach_get("select", w); A[a, sd] = w
        out[nm + "|sel" + md] = A
    print("RESULT", nm, len(me.vertices), len(me.polygons), flush=True); D.objects.remove(o, True)
np.savez_compressed("/w/masks.npz", **out)
