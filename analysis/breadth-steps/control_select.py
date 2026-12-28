"""Control of C13: 2.79b's own Select Random on the cube x 3, seed 7, 46 percent.   old.sh OLD WORK control_select.py"""
import bpy, numpy as np
C = bpy.context; bpy.ops.mesh.primitive_cube_add(); o = C.object; s = o.modifiers.new("s", "SUBSURF"); s.levels = 3; bpy.ops.object.modifier_apply(modifier="s"); bpy.ops.object.mode_set(mode="EDIT"); C.tool_settings.mesh_select_mode = (True, False, False); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.mesh.select_random(percent=46, seed=7); bpy.ops.object.mode_set(mode="OBJECT")
k = "".join("1" if v.select else "0" for v in o.data.vertices); open("/w/control.txt", "w").write(k + "\n"); print("RESULT", len(k), k.count("1"))
