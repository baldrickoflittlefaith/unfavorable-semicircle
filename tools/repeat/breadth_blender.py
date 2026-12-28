"""Makes the 3D model of the BREADTH videos in Blender, step by step, from an empty scene. Written to be read.

    In the program:       Scripting layout, Text Editor, "New", paste all of this, "Run Script". It takes a few seconds.
    Without a window:     blender -b -P breadth_blender.py        this also saves breadth.blend, breadth_cube.txt and breadth_mesh.txt in the current folder

Use Blender 2.79b, in which it was tested. It also runs in 4.2.23, but gives another model there: that version numbers the corners of
a subdivided cube in another order, and its Select Random takes exactly half of them. The script says whether the sizes are BREADTH's.
Nothing in the open scene is deleted. Start with an empty one to see only the nine objects.

Every step stays in the scene as an object of its own, from left to right, 10 units apart. One unit is 20.99 levels of colour.
FOUND FROM THE VIDEOS: the order of the steps, the three seeds, and that corner 113 is missing.
FITTED TO THE VIDEOS:  LIMIT, SHRINK, UNIT and the sides of the four regions. They are close, not exact: the list is 57 edges too long."""
import os
import bpy, bmesh

SEEDS = (1, 2, 4)            # the numbers given to Select Random in steps 2, 6 and 7. Change one to see what it does
EXTRA = 113                  # one more corner deleted in step 2. The reason is not known
LIMIT = 0.16886502           # "Clamp" of Solidify: no corner moves further than this times its shortest edge
SHRINK = 0.56570718          # step 7: the selected corners are scaled by this
UNIT = 20.99                 # levels of colour in one unit of Blender
REGIONS = [(-1.65262539, 8.59219099, -10.35761584, 95), (-95, 95, 2.67386598, 4.98458704),      # step 8, in levels from the middle:
           (38.27259109, 47.69297527, -78, 78), (-95, 95, -22.6, -21.8)]                        # red from, to, green from, to
EXPECTED = [(386, 768), (177, 168), (354, 405), (5664, 12144), (90624, 284928), (45084, 70553), (45084, 70553), (17365, 18675), (277840, 576640)]

NEW = bpy.app.version >= (2, 80, 0); scene = bpy.context.scene; steps = []


def activate(o):
    """Selects one object alone and makes it the active one. The commands differ between old and new versions."""
    if NEW:
        for x in scene.objects: x.select_set(x == o)
        bpy.context.view_layer.objects.active = o
    else:
        for x in scene.objects: x.select = (x == o)
        scene.objects.active = o


def add(name, mesh):
    o = bpy.data.objects.new(name, mesh)
    if NEW: scene.collection.objects.link(o)
    else: scene.objects.link(o)
    return o


def keep(name):
    """Leaves a copy of the model as it is now, and prints its size."""
    size = (len(model.data.vertices), len(model.data.edges)); right = size == EXPECTED[len(steps)]; steps.append(right)
    copy = add("%d %s" % (len(steps), name), model.data.copy()); copy.location.x = 10 * len(steps)
    print("step %d  %-34s corners %6d  edges %6d  faces %6d  %s" % (len(steps), name, size[0], size[1], len(model.data.polygons), "as expected" if right else "NOT as expected"))


def modifier(kind, **settings):
    """Adds a modifier with Blender's own settings, except those named here, and applies it."""
    activate(model); m = model.modifiers.new("step", kind)
    for k, v in settings.items():
        if hasattr(m, k): setattr(m, k, v)
    bpy.ops.object.modifier_apply(modifier=m.name)


def select_random(seed):
    """Edit Mode, vertex select, Select > Select Random with 50% and this seed."""
    activate(model); bpy.ops.object.mode_set(mode="EDIT"); bpy.context.tool_settings.mesh_select_mode = (True, False, False)
    bpy.ops.mesh.select_all(action="DESELECT")
    if NEW: bpy.ops.mesh.select_random(ratio=0.5, seed=seed)
    else: bpy.ops.mesh.select_random(percent=50, seed=seed)
    bpy.ops.object.mode_set(mode="OBJECT")


def delete_selected():
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.delete(type="VERT"); bpy.ops.object.mode_set(mode="OBJECT")


# 1. The cube, side 2, typed in corner by corner and face by face. In Blender 2.74 to 2.77a, Add > Mesh > Cube makes exactly this list.
#    In 2.78 and later each face starts at another corner, which changes the numbers of the corners after subdivision.
bm = bmesh.new(); corners = [bm.verts.new((x, y, z)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
for face in ("1320", "3762", "7546", "5104", "0264", "5731"): bm.faces.new([corners[int(k)] for k in face])
bm.normal_update(); mesh = bpy.data.meshes.new("cube"); bm.to_mesh(mesh); bm.free(); model = add("model", mesh)
modifier("SUBSURF", levels=3, use_limit_surface=False); keep("cube, subdivided 3 times")
if bpy.app.background:
    with open("breadth_cube.txt", "w") as f:
        f.write("# BREADTH after step 1, from breadth_blender.py: a cube of side 2, subdivided three times. v: a corner, x y z in Blender's units. e: an edge, two corners counted from 0. f: a face, four corners\n")
        f.writelines("v %.6f %.6f %.6f\n" % tuple(v.co) for v in model.data.vertices); f.writelines("e %d %d\n" % tuple(e.vertices) for e in model.data.edges)
        f.writelines("f %d %d %d %d\n" % tuple(p.vertices) for p in model.data.polygons)

# 2. Half of the corners are deleted at random.
select_random(SEEDS[0]); model.data.vertices[EXTRA].select = True; delete_selected(); keep("random corners deleted")

# 3. Solidify gives every corner a second one, 5 units away through the middle. The clamp keeps that distance small wherever a
#    corner still has an edge. A corner without an edge has nothing to limit it and lands on the far side.
modifier("SOLIDIFY", thickness=5.0, thickness_clamp=LIMIT); keep("Solidify")
if bpy.app.background:
    with open("breadth_mesh.txt", "w") as f:
        f.write("# BREADTH after step 3, from breadth_blender.py, seed %d. v: a corner, x y z in Blender's units. e: an edge, two corners counted from 0\n" % SEEDS[0])
        f.writelines("v %.6f %.6f %.6f\n" % tuple(v.co) for v in model.data.vertices); f.writelines("e %d %d\n" % tuple(e.vertices) for e in model.data.edges)

# 4 and 5. Two full turns in 16 steps, which are the modifier's own settings. The first is about Z, the second about Y.
modifier("SCREW", axis="Z"); keep("Screw about Z")
modifier("SCREW", axis="Y"); keep("Screw about Y")

# 6. Half of the corners are deleted at random again.
select_random(SEEDS[1]); delete_selected(); keep("random corners deleted again")

# 7. Half of those left are moved towards their common middle, as the Scale command does.
select_random(SEEDS[2]); chosen = [v for v in model.data.vertices if v.select]
middle = [sum(v.co[i] for v in chosen) / len(chosen) for i in range(3)]
for v in chosen: v.co = [middle[i] + (v.co[i] - middle[i]) * SHRINK for i in range(3)]
keep("random corners moved inwards")

# 8. Everything inside four upright regions is deleted, as if selected with a rectangle in the view from above.
for v in model.data.vertices:
    x, y = v.co[0] * UNIT, v.co[1] * UNIT; v.select = any(a < x < b and c < y < d for a, b, c, d in REGIONS)
for part in list(model.data.edges) + list(model.data.polygons): part.select = all(model.data.vertices[k].select for k in part.vertices)
activate(model); delete_selected(); keep("regions deleted")

# 9. The last full turn, about Z. Each edge becomes a ring of 16 faces, and the faces are what BREADTH sends.
modifier("SCREW", axis="Z"); keep("Screw about Z, the result")

bpy.data.objects.remove(model, do_unlink=True)
print("Blender %s: %s" % (bpy.app.version_string, "every step has the size of BREADTH's" if all(steps) else "this is NOT BREADTH's model: another version or other settings"))
if bpy.app.background: bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("breadth.blend"))
