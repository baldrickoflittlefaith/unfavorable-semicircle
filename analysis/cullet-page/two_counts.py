"""Why one test found 8 corners of 256 in place in Blender 4.2.23 and another 12.   BLENDER_PYTHON -B two_counts.py new-subsurf-cube-3.npz
The npz is made by analysis/dual-faces/make.py. inside.py counts corners by their place on the 9 x 9 net, best of 8 turnings; claims.py gives each corner a number at its first appearance in the list, and compares the numbers."""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../cullet-blender")); import inside
def name(F): r = {}; return [r.setdefault(tuple(x) if isinstance(x, (list, tuple)) else x, len(r)) for f in F for x in f]
new = inside.new(); cul = inside.cullet; F = np.load(sys.argv[1])["F"].tolist(); a = name(cul)
print("the list of one square (inside.py) and of each cube face (claims.py) are the same after renaming:", [name(F[64 * k:64 * k + 64]) == name(new) for k in range(6)])
for t, L in (("4.2.23", new), ("2.78, rule from the source", inside.ccg())):
    b = name(L); same = [i for i in range(256) if a[i] == b[i]]
    print("%s | counted by place, best of 8 turnings: %d | counted by first appearance: %d, at places %s of the list" % (t, inside.best(L)[0], len(same), same if len(same) < 40 else "all"))
