"""Reads the nine objects left by tools/repeat/breadth_blender.py out of breadth.blend into steps.npz. Run in the same Blender (run.sh)."""
import bpy, numpy as np
bpy.ops.wm.open_mainfile(filepath="breadth.blend"); d = {}
for o in bpy.data.objects:
    if o.name[0].isdigit(): k = o.name[0]; d["v" + k] = np.array([v.co[:] for v in o.data.vertices]); d["e" + k] = np.array([e.vertices[:] for e in o.data.edges])
np.savez("steps.npz", **d)
