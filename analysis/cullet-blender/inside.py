"""Test A: the 64 small faces of one coarse face of four corners, by program. env/bin/python -B inside.py"""
import bpy
CUL = [[(S, x + a, y + b) for a, b in ((0, 0), (0, 1), (1, 1), (1, 0))] for S in range(4) for y in range(4) for x in range(4)]
def net(S, x, y):
    """place on the 9 x 9 net of block S's column x, row y (0,0 the middle; x runs along the inner edge shared with the next block). Coarse corners 0 1 2 3 at (0,0) (8,0) (8,8) (0,8)"""
    c = [(0, 0), (8, 0), (8, 8), (0, 8)][S]; n = [(4, 0), (8, 4), (4, 8), (0, 4)]; mx = n[S]; my = n[S - 1]     # row 0 goes to the middle of edge S, column 0 to that of edge S-1
    return (4 + x * (mx[0] - 4) // 4 + y * (my[0] - 4) // 4, 4 + x * (mx[1] - 4) // 4 + y * (my[1] - 4) // 4)
cullet = [[net(*q) for q in f] for f in CUL]             # rows 0 of a block = column 0 of the next: rings.txt
def ccg():
    """Blender 2.78, subsurf_ccg.c: ccgDM_copyFinalLoopArray, names of points by getFaceIndex, places from which corner and edge they belong to"""
    g = 5; P = [(0, 0), (8, 0), (8, 8), (0, 8)]; mid = lambda a, b: ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    def at(S, x, y):
        v = P[S]; e = mid(P[S], P[(S + 1) % 4]); p = mid(P[S - 1], P[S])
        if x == g - 1 and y == g - 1: return v
        if x == g - 1: return (v[0] + (e[0] - v[0]) * (g - 1 - y) // 4, v[1] + (e[1] - v[1]) * (g - 1 - y) // 4)       # on edge S
        if y == g - 1: return (v[0] + (p[0] - v[0]) * (g - 1 - x) // 4, v[1] + (p[1] - v[1]) * (g - 1 - x) // 4)       # on edge S-1
        if x == 0 and y == 0: return (4, 4)
        if x == 0: S, x, y = (S + 3) % 4, y, 0; e = mid(P[S], P[(S + 1) % 4]); p = e                                   # inner edge of S-1
        if y == 0: e = mid(P[S], P[(S + 1) % 4]); return (4 + (e[0] - 4) * x // 4, 4 + (e[1] - 4) * x // 4)
        return (4 + (e[0] - 4) * x // 4 + (p[0] - 4) * y // 4, 4 + (e[1] - 4) * x // 4 + (p[1] - 4) * y // 4)
    return [[at(S, x, y), at(S, x, y + 1), at(S, x + 1, y + 1), at(S, x + 1, y)] for S in range(4) for y in range(4) for x in range(4)]
def new(levels=3):
    """the installed Blender, modifier Simple, on a square: places from positions"""
    me = bpy.data.meshes.new("p"); me.from_pydata([(0, 0, 0), (8, 0, 0), (8, 8, 0), (0, 8, 0)], [], [(0, 1, 2, 3)]); ob = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new("s", "SUBSURF"); m.subdivision_type = "SIMPLE"; m.levels = levels
    e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); return [[tuple(round(c) for c in e.vertices[v].co[:2]) for v in p.vertices] for p in e.polygons]
def nested(osd, levels=3):
    """level by level, children in the parent's corner order. osd: OpenSubdiv's corners (child j keeps corner j at place j); else corner first, next edge, middle, last edge"""
    F = [[(0, 0), (8, 0), (8, 8), (0, 8)]]; mid = lambda a, b: ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    for _ in range(levels):
        N = []
        for f in F:
            c = mid(f[0], f[2])
            for j in range(4):
                q = [None] * 4; q[j], q[(j + 1) % 4], q[(j + 2) % 4], q[(j + 3) % 4] = f[j], mid(f[j], f[(j + 1) % 4]), c, mid(f[j - 1], f[j]); N.append(q if osd else q[j:] + q[:j])
        F = N
    return F
def best(A):
    """over the 8 turnings of the square: corners in the same place of the list (of 256), faces in the same place whatever their first corner (of 64)"""
    r = (0, 0)
    for k in range(8):
        def t(p):
            x, y = p
            if k >= 4: x, y = y, x
            for _ in range(k % 4): x, y = 8 - y, x
            return (x, y)
        B = [[t(p) for p in f] for f in A]; r = max(r, (sum(a == b for f, g in zip(B, cullet) for a, b in zip(f, g)), sum(set(f) == set(g) for f, g in zip(B, cullet))))
    return r
if __name__ == "__main__":
    print("agreement with CULLET's order inside a coarse face: corners of 256, faces of 64 (first corner free), best of 8 turnings")
    for n, A in (("Blender 2.78 and 2.79 (CCGSubSurf, rule from the source)", ccg()), ("Blender %s (run)" % bpy.app.version_string, new()), ("OpenSubdiv, level by level (rule from the source)", nested(True)), ("level by level, corner first (generic)", nested(False))):
        c, f = best(A); print("  %-58s %3d  %2d %s" % (n, c, f, "SAME" if c == 256 else ""))
