"""python -B blocks_match.py WORK/blocks_start.json WORK/blocks.json"""
import sys, json; src = open("../cullet-blender/replay.py").read(); a = src.index("def rounds(g)"); b = src.index("ring = {}"); exec(src[a:b]); a = src.index("def lab(F):"); b = src.index("LW = lab(want)"); exec(src[a:b])
want = json.load(open(sys.argv[1]))["want"]; D = json.load(open(sys.argv[2])); LW = lab(want); RW = rounds(LW)
for k, L in D.items():
    n = sum(L.values()); full = 0; three = 0; starts = set(); worst = 80; pre = 0
    for s, c in L.items():
        F = json.loads(s); full += c * (F == want); g = lab(F); R = [rot(x, y) for x, y in zip(rounds(g), RW)]; three += c * all(x >= 0 for x in R); starts.add(tuple(R)); worst = min([worst] + [-x for x in R if x < 0]); pre = max(pre, sum(x == y for x, y in zip(g, LW)))
    print("%-40s runs %d, different lists %d | all 280 faces, corner for corner: %d | three rounds of 80, start free: %d | most faces in place: %d of 280" % (k, n, len(L), full, three, pre))
