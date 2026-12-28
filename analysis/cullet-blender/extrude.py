"""Twenty squares extruded three times by the editor's own operators, in the real Blender. env/bin/python -B extrude.py OUT.json"""
import bpy, bmesh, sys, json
from mathutils import Matrix
def run(saved, pad, times=3):
    junk = [bytearray(1000 + 977 * k) for k in range(pad)]
    b = bmesh.new()
    for i in range(20): bmesh.ops.create_grid(b, x_segments=1, y_segments=1, size=1, matrix=Matrix.Translation((3 * i, 0, 0)))
    me = bpy.data.meshes.new("m"); b.to_mesh(me); b.free(); ob = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    edges = [list(e.vertices) for e in me.edges]; bpy.context.tool_settings.mesh_select_mode = (False, False, True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    for k in range(times):
        bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate=dict(value=(0, 0, 1)))
        if saved: bpy.ops.object.mode_set(mode="OBJECT"); bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.object.mode_set(mode="OBJECT"); F = [list(p.vertices) for p in me.polygons]; Z = [[round(me.vertices[v].co.z) for v in f] for f in F]; X = [round(sum(me.vertices[v].co.x for v in f) / len(f)) for f in F]; bpy.data.objects.remove(ob); return dict(faces=F, z=Z, x=X, edges=edges)
json.dump(dict(runs=[dict(saved=s, pad=p, **run(s, p)) for s in (False, True) for p in range(5)], version=bpy.app.version_string), open(sys.argv[1], "w"))
