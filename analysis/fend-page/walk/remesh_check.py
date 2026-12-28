"""Gives FEND.obj, which fend_read.py writes, to Blender's Remesh, and counts the squares. blender -b --python remesh_check.py   (in the folder with FEND.obj; run in 2.79b; the older names of Blender 2.7 are used)
The boxes are named as on the page: left or right (red), top or bottom (green), dark or light (blue), each about the middle of the cube."""
import bpy, numpy as np
bpy.ops.import_scene.obj(filepath="FEND.obj", axis_forward="Y", axis_up="Z")
C = bpy.context; o = C.selected_objects[0]; C.scene.objects.active = o; print("RESULT version", bpy.app.version_string, "| net:", len(o.data.vertices), "points,", len(o.data.polygons), "squares")
m = o.modifiers.new("Remesh", "REMESH"); m.mode = "SMOOTH"; m.scale = .9
for depth in (7, 8, 9):
    m.octree_depth = depth; C.scene.update(); q = o.to_mesh(C.scene, True, "PREVIEW"); V = np.zeros(3 * len(q.vertices), np.float32); q.vertices.foreach_get("co", V); F = np.zeros(len(q.loops), np.int32); q.loops.foreach_get("vertex_index", F); V = V.reshape(-1, 3); X = V[F.reshape(-1, 4)].mean(1)
    P = np.array([v.co for v in o.data.vertices]); mid = (P.min(0) + P.max(0)) / 2; box = ((X > mid) * [4, 2, 1]).sum(1); turn = int((np.diff(box) != 0).sum()); print("RESULT octree depth", depth, "|", len(X), "squares | in the eight boxes:", np.bincount(box, minlength=8).tolist(), "| order of the boxes by the middle place of their squares:", np.argsort([np.median(np.flatnonzero(box == k)) for k in range(8)]).tolist(), flush=True)
    bpy.data.meshes.remove(q)
