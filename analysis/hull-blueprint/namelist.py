"""namelist.py A.npz B.npz HEADS URLS LIMIT : numbers of names in the package's own list, read at the places where public files agree with each piece of the sound. Names are printed only if they stand in five projects or more.
Run: python3 namelist.py A.npz B.npz HEADS URLS .985"""
import sys, os, struct, numpy as np, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "season15", "ue4")); import uasset
H, U, lim = sys.argv[3], sys.argv[4], float(sys.argv[5]); own = {l.split()[0]: "/".join(l.split()[1].split("/")[3:5]) for l in open(U)}; cache = {}; pro = collections.defaultdict(set)
for f in os.listdir(H):
    if "." in f: continue
    try: N = uasset.parse(open(H+"/"+f, "rb").read())["names"]
    except Exception: continue
    for a in N: pro[a].add(own.get(f, f))
def load(f):
    if f not in cache:
        b = open(H+"/"+f, "rb").read()
        try: cache[f] = (b, uasset.parse(b)["names"])
        except Exception: cache[f] = (b, None)
    return cache[f]
def names(npz):
    d = np.load(npz); z, S, g = d["z"], d["start"], float(d["g"]); n = 128; got = collections.defaultdict(lambda: collections.defaultdict(set))
    for w in range(len(S)):
        for r in range(5):
            if d["best"][w, r] < lim: continue
            b, N = load(str(d["names"][d["which"][w, r]])); p = int(d["pos"][w, r])
            if not N: continue
            for q in range(4, n-24):
                if p+q+24 > len(b): break
                a, x, t, y, size, _ = struct.unpack_from("<iiiiii", b, p+q)
                if 0 < a < len(N) and x == 0 and 0 < t < len(N) and y == 0 and N[t].endswith("Property") and not N[a].endswith("Property") and N[a] != "None" and 0 <= size < 5000:
                    i = int(S[w])+q; got[i][N[a]].add(1); got[i+8][N[t]].add(1)
                    if N[t] in ("StructProperty", "NameProperty", "ByteProperty"):
                        v, y = struct.unpack_from("<ii", b, p+q+24) if p+q+32 <= len(b) and q+32 < n else (-1, 0)
                        if 0 < v < len(N) and y == 0 and N[v] != "None": got[i+24][N[v]].add(1)
    o = collections.defaultdict(list)
    for i, c in got.items():
        if len(c) == 1 and i < len(z): o[next(iter(c))].append((z[i]-128)/g+128)   # only where all good files say the same name
    return o, 128-128/g+3
A, floor = names(sys.argv[1]); B, floorb = names(sys.argv[2]); M = lambda v: "%4d %6.1f %5.1f" % (len(v), np.median(v), np.std(v)) if len(v) else "   0      -     -"
print("name, by letter                    | piece A: places, middle height, spread | piece B (heights under %.0f are cut off)" % floorb); D = []
for a in sorted(set(A) | set(B), key=str.lower):
    if len(A.get(a, []))+len(B.get(a, [])) < 2 or len(pro[a]) < 5: continue
    print("%-34s | %s | %s" % (a, M(A.get(a, [])), M(B.get(a, []))))
    if len(A.get(a, [])) >= 3 and len(B.get(a, [])) >= 3 and np.median(B[a]) > floorb+3: D.append((a, np.median(B[a])-np.median(A[a])))
print("names read in both pieces, B less A:", [(a, round(float(v), 1)) for a, v in D])
