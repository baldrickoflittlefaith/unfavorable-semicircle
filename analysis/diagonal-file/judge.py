"""Question 3: are there two pieces at their right distance? Highest likeness of true and of mixed pieces by kind.   python3 judge.py SEARCH.tsv > judge.txt"""
import sys, ast, collections
W = {"byte": 1, "signed byte": 1, "16 low first": 2, "16 high first": 2, "32 bits": 4, "fraction": 4, "24 bits": 3}; best = collections.defaultdict(lambda: [0, 0, 0, 0]); files = {}; pairs = []; over = collections.Counter(); better = [0, 0]
for l in open(sys.argv[1]):
    kind, tag, num, size, r, a, b, h = l.rstrip("\n").split("\t"); files[num] = (kind, int(size)); z = best[kind, r]; z[0] += 1; z[1] = max(z[1], float(a)); z[2] = max(z[2], float(b)); better[float(a) > float(b)] += 1; H = ast.literal_eval(h); w = W[r]
    for i, x in enumerate(H):
        over[kind] += 1
        for y in H[i + 1:]:
            if x[0] == y[0] and x[1] != y[1] and abs((y[2] - x[2]) - (1 if x[0] == "forward" else -1) * (y[1] - x[1]) * w) <= 3 * w: pairs.append((kind, tag, num, r, x, y))
print("files %d, bytes %.1f thousand million; kinds %s" % (len(files), sum(s for k, s in files.values()) / 1e9, dict(collections.Counter(k for k, s in files.values()))))
print("reading of a file in which a true piece is above the mixed ones: %d, below or equal: %d" % (better[1], better[0]))
print("two pieces at their right distance (FOUND): %d" % len(pairs), pairs[:10])
print("places above 0.25, by kind:", dict(over))
for k, z in sorted(best.items()): print("%-10s %-14s files %5d; highest likeness of true pieces %.3f, of mixed pieces %.3f" % (*k, *z[:3]))
