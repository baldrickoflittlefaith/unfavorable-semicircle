"""R7: Blender 2.79b's compositor node Mix, mode Hue, on six corners and eight second colours whose numbers differ by one step of 255.   sh analysis/breadth-mixed/old.sh OLD WORK hue_blend.py | grep RESULT"""
import bpy, itertools
sc = bpy.context.scene; CO = [(190, 74, 91), (62, 107, 181), (99, 36, 61), (50, 107, 170), (111, 156, 81), (131, 67, 189)]; BIT = list(itertools.product((0, 1), repeat=3)); W, H = len(BIT), len(CO)
def image(nm, f):
    im = bpy.data.images.new(nm, W, H, float_buffer=True); im.colorspace_settings.name = "Non-Color"; im.pixels = [v for y in range(H) for x in range(W) for v in (*[a / 255 for a in f(x, y)], 1.0)]; im.update(); return im
def run(base, mode):
    sc.use_nodes = True; t = sc.node_tree; t.nodes.clear(); a = t.nodes.new("CompositorNodeImage"); a.image = image("a", lambda x, y: CO[y]); b = t.nodes.new("CompositorNodeImage"); b.image = image("b", lambda x, y: [base + v for v in BIT[x]]); m = t.nodes.new("CompositorNodeMixRGB"); m.blend_type = mode; m.inputs[0].default_value = 1; o = t.nodes.new("CompositorNodeComposite")
    t.links.new(a.outputs[0], m.inputs[1]); t.links.new(b.outputs[0], m.inputs[2]); t.links.new(m.outputs[0], o.inputs[0]); r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.dither_intensity = 0; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"; sc.display_settings.display_device = "None"; r.filepath = "/w/hue.png"; bpy.ops.render.render(write_still=True)
    i = bpy.data.images.load("/w/hue.png"); i.colorspace_settings.name = "Non-Color"; p = list(i.pixels); bpy.data.images.remove(i); return [[tuple(int(round(v * 255)) for v in p[4 * (y * W + x):4 * (y * W + x) + 3]) for x in range(W)] for y in range(H)]
print("RESULT", bpy.app.version_string, "sequencer blend modes:", [e.identifier for e in bpy.types.Sequence.bl_rna.properties["blend_type"].enum_items] if "blend_type" in bpy.types.Sequence.bl_rna.properties else "none")
def want(c, b):
    if b in ((0, 0, 0), (1, 1, 1)): return c
    return tuple(max(c) if v else min(c) for v in b)
for base in (0, 40, 120):
    R = run(base, "HUE"); print("RESULT second colour", base, "to", base + 1, ": equal to the rule within 1 level:", sum(max(abs(p - q) for p, q in zip(R[y][x], want(CO[y], BIT[x]))) <= 1 for y in range(H) for x in range(W)), "of", W * H); print("RESULT   corner", CO[0], "->", R[0])
R = run(40, "COLOR"); print("RESULT   mode Color instead:", R[0])
