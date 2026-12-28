"""Cubes subdivided three times in several ways: the order of their corners. 2.79b: old.sh OLD WORK cubes.py; 4.2: python cubes.py in WORK. Leaves cubes-VERSION.npz (start mesh | way)"""
import bpy, bmesh, numpy as np
C = bpy.context; old = bpy.app.version < (2, 80, 0); out = {}
def link(me): o = bpy.data.objects.new("o", me); (C.scene.objects if old else C.collection.objects).link(o); return o
def ev(o):
    if old: C.scene.update(); return o.to_mesh(C.scene, True, "PREVIEW")
    C.view_layer.update(); return bpy.data.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get()))
def sub(me, *lv):
    o = link(me)
    for n in lv: m = o.modifiers.new("m", "SUBSURF"); m.levels = n
    return ev(o)
def seq(me, *lv):
    for n in lv: me = sub(me, n)
    return me
def edit(me, cuts):
    b = bmesh.new(); b.from_mesh(me)
    for c in cuts: bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=c, use_grid_fill=True, smooth=1.)
    r = bpy.data.meshes.new("e"); b.to_mesh(r); return r
def tosphere(me): return me
st = {"startup": bpy.data.objects["Cube"].data}; bpy.ops.mesh.primitive_cube_add(); st["added"] = C.object.data
b = bmesh.new(); bmesh.ops.create_cube(b, size=2.); q = bpy.data.meshes.new("q"); b.to_mesh(q); st["bmesh"] = q
for k, me in st.items():
    for w, f in {"3": lambda: sub(me, 3), "1+1+1": lambda: sub(me, 1, 1, 1), "1+2": lambda: sub(me, 1, 2), "2+1": lambda: sub(me, 2, 1), "edit 1,1,1": lambda: edit(me, (1, 1, 1)), "edit 7": lambda: edit(me, (7,)), "edit 3,1": lambda: edit(me, (3, 1)), "edit 1, sub 2": lambda: sub(edit(me, (1,)), 2)}.items():
        r = f(); v = np.array([x.co for x in r.vertices]); out[k + "|" + w + "|v"] = v; out[k + "|" + w + "|e"] = np.array([x.vertices for x in r.edges]); print("RESULT", bpy.app.version_string, k, w, len(v), len(r.edges))
np.savez_compressed(("/w/" if old else "") + "cubes-" + ("279" if old else "42") + ".npz", **out)
