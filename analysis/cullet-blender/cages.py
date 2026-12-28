"""CULLET's coarse faces, in the order sent, corners in the order sent. python -B cages.py WORK   (WORK/cage.pkl from analysis/cullet-shape/mesh.py) -> WORK/cages.json"""
import sys, pickle, json
M = pickle.load(open(sys.argv[1] + "/cage.pkl", "rb")); pp = M["polypart"]; out = []
for ip, ids in enumerate(M["grids"]): out.append((int(pp[ip]), [int(g[-1, -1]) for g in ids], [int(g.shape[0] == 5 and g.shape[1] == 5) for g in ids]))
json.dump(out, open(sys.argv[2], "w"))
if __name__ == "__main__":
    for p in map(int, sys.argv[3:]):
        ren = {}; print("part", p)
        for ip, (q, c, w) in enumerate(out):
            if q == p: print("  ", ip, " ".join("%d" % ren.setdefault(x, len(ren)) for x in c))
