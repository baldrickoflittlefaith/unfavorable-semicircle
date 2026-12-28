"""Start of the twenty blocks as in analysis/cullet-blender/replay.py. python -B blocks_start.py WORK/cages.json EDGES.json WORK/blocks_start.json"""
import sys, json, importlib.util; sys.path.insert(0, "../cullet-blender"); from hash import groups
C = json.load(open(sys.argv[1])); EO = json.load(open(sys.argv[2])); sent = [c for p, c, w in C if 6 <= p <= 25]; turned = [None] * 20
for f, (l, b, s) in zip(sent, groups(sent)):
    if l == "0-1": turned[b] = int(not (f[0] in sent[b] and f[1] in sent[b]))
out = {}
for nm, eo in (("read", EO), ("plain", [[0, 1, 2, 3]] * 20)):
    V, E, F = [], [], []
    for b in range(20):
        V += [(3 * b, 0, 0), (3 * b + 1, 0, 0), (3 * b + 1, 1, 0), (3 * b, 1, 0)]; c = [4 * b + i for i in range(4)]
        if turned[b]: q = [c[0], c[3], c[2], c[1]]; F.append(q); o = q
        else: F.append(c); o = [c[0], c[3], c[2], c[1]]
        E += [sorted((o[s], o[(s + 1) % 4])) for s in eo[b]]
    out[nm] = [V, E, F]
r = {}; out["want"] = [[r.setdefault(x, len(r)) for x in f] for f in sent]; json.dump(out, open(sys.argv[3], "w"))
