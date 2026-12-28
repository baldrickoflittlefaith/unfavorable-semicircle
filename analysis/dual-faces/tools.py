"""Y3: which tool lists corners 2 3 1? old.sh OLD tools.py"""
import bpy, bmesh
import sys; sys.path.insert(0,"/s"); from tri import *
import addon_utils
def edit(fn):
    me=grid(100); o=link(me); C.scene.objects.active=o; o.select=True; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); fn(); bpy.ops.object.mode_set(mode="OBJECT"); return o.data
for q in ("BEAUTY","FIXED","FIXED_ALTERNATE","SHORTEST_DIAGONAL"): tell(edit(lambda:bpy.ops.mesh.quads_convert_to_tris(quad_method=q)),Q0,100,"editor, Ctrl T, "+q)
tell(edit(lambda:(bpy.ops.mesh.flip_normals(),bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY"))),Q0,100,"editor, normals flipped, Ctrl T")
tell(edit(lambda:(bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY"),bpy.ops.mesh.flip_normals())),Q0,100,"editor, Ctrl T, normals flipped")
for r in (.9995,.9999): o=link(grid(100)); m=o.modifiers.new("d","DECIMATE"); m.ratio=r; tell(out(o),Q0,100,"Decimate %.4f"%r)
for r in (.9995,): o=link(grid(100)); m=o.modifiers.new("d","DECIMATE"); m.ratio=r; m.use_collapse_triangulate=True; tell(out(o),Q0,100,"Decimate %.4f, triangulate on"%r)
me=grid(100); me.calc_tessface(); print("RESULT tessfaces, first",[tuple(t.vertices) for t in me.tessfaces[:2]])
