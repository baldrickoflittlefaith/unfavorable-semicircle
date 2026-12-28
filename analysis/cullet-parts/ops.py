"""Helpers for the runs inside Blender 2.79b (imported by drum.py, box.py, ...). Everything is done with the editor's own tools."""
import bpy, bmesh
O = bpy.ops.mesh
def clear():
    if bpy.context.object and bpy.context.object.mode != "OBJECT": bpy.ops.object.mode_set(mode="OBJECT")
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, True)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
def edit(kind="FACE"): bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_mode(type=kind)
def leave(): bpy.ops.object.mode_set(mode="OBJECT")
def bm(): return bmesh.from_edit_mesh(bpy.context.object.data)
def pick(faces=None, edges=None):
    """select by rule; rule gets the element"""
    b = bm(); O.select_all(action="DESELECT"); n = 0
    for x in (b.faces if faces else b.edges):
        if (faces or edges)(x): x.select_set(True); n += 1
    b.select_flush_mode(); bmesh.update_edit_mesh(bpy.context.object.data); return n
def faces(ob=None): me = (ob or bpy.context.object).data; return [list(p.vertices) for p in me.polygons]
def new(V, E, F): me = bpy.data.meshes.new("m"); me.from_pydata(V, E, F); me.update(); o = bpy.data.objects.new("o", me); bpy.context.scene.objects.link(o); bpy.context.scene.objects.active = o; o.select = True; return o
def apply(kind, **k):
    o = bpy.context.object; m = o.modifiers.new("x", kind)
    for a, b in k.items(): setattr(m, a, b)
    bpy.ops.object.modifier_apply(apply_as="DATA", modifier=m.name)
