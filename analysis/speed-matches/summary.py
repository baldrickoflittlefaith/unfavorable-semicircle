"""python3 -I summary.py stage2.tsv : how many pieces agree, and at what speed"""
import sys, json, collections
n = collections.Counter(); left = tot = 0; rows = []
for l in open(sys.argv[1]):
    tag, a, b, js = l.rstrip("\n").split("\t"); d = json.loads(js); best = (0, 0, "", None)
    for sc, v in d.items():
        w = sum(1 for x in v["left"] if x); left += w; tot += 8
        if v["agree"]:
            on = [v["best"][i] for i in v["on"]]; best = max(best, (v["agree"], v["of"], sc, (sorted(x[2] for x in on)[len(on)//2], on[0][1], on[0][3], round(max(x[0] for x in on), 2), v["whole"])), key=lambda x: x[0])
    k = tag.split()[0]; n[(k, best[0], "normal speed" if best[3] and abs(best[3][0]-1) < .025 and best[0] > 1 else "")] += 1; rows.append((best[0], k, a, b, best))
for r in sorted(rows, key=lambda r: -r[0]):
    if r[0] > 1: print(r)
print(sorted(n.items(), key=str)); print("small pieces left out:", left, "of", tot)
