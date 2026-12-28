"""rows2_read.py SCANDIR: which distances last, second version of test A3.   python -B rows2_read.py SCANDIR > rows2_read.txt"""
import sys, glob, collections
T = collections.defaultdict(list)
for l in sorted({l for f in glob.glob(sys.argv[1] + "/rows2-*.tsv") for l in open(f)}):   # three files stand twice in the list
    n, c, t, L, a, b, d = l.rstrip("\n").split("\t"); T[n, c].append((int(L), int(t), float(a), float(b), float(d)))
print("sound, side: distance in samples (stretches with it, first at second, likeness at 1, 2 and 8 distances)"); k = 0
for (n, c), v in sorted(T.items()):
    G = []
    for z in sorted(v):
        if G and z[0] - G[-1][-1][0] <= max(1, z[0] / 1000): G[-1].append(z)
        else: G.append([z])
    G.sort(key=len, reverse=True); k += 1
    print("%s, %s: " % (n, c) + "; ".join("%d (%d, %d s, %.2f %.2f %.2f)" % (max(g, key=lambda z: z[2])[0], len(g), min(z[1] for z in g), *max(g, key=lambda z: z[2])[2:]) for g in G[:5]) + (" and %d more" % (len(G) - 5) if len(G) > 5 else ""))
print("sides with a lasting distance:", k)
