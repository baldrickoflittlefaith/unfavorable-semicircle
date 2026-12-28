"""newing_free.py : how many sounds of BELT and BROTHER are not dictated by a loop, and how many kinds are among them? Groups of analysis/sn-samples/sounds-*.tsv, sounds of 0.05 s and more. A sound is LOOPED if it and the two before it have already come in this order in the same soundtrack and side."""
import collections, numpy as np
rng = np.random.default_rng(1)
def free(r): seen, o = set(), []; [(o.append(r[i]) if (k := tuple(r[i-2:i+1])) not in seen else None, seen.add(k)) for i in range(2, len(r))]; return o
for s in ("BE", "BR"):
    D = collections.defaultdict(list)
    for l in open(f"analysis/sn-samples/sounds-{s}.tsv"):
        t, sd, a, d, g, v = l.rstrip("\n").split("\t")
        if g.isdigit(): D[t, sd].append(int(g))
    allf = []
    for (t, sd), r in sorted(D.items()):
        f = free(r); c = collections.Counter(f); sh = np.mean([len(free(list(rng.permutation(r)))) for _ in range(20)]); allf += f if sd == "L" else []
        print("%s %s: %d grouped sounds, %d not looped (order shuffled: %.0f), %d kinds among them, 34 commonest cover %.2f" % (t, sd, len(r), len(f), sh, len(c), sum(v for _, v in c.most_common(34))/max(1, len(f))))
    c = collections.Counter(allf); n = len(allf); print("== %s, left sides together: %d not looped, %d kinds, 34 commonest cover %.2f, 60 %.2f; kinds met once %d" % (s, n, len(c), sum(v for _, v in c.most_common(34))/n, sum(v for _, v in c.most_common(60))/n, sum(v == 1 for v in c.values())))
