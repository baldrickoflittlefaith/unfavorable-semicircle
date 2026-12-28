"""Joins samples that are pieces of one longer sound into voices.   python -B voices.py NOTES.tsv [OUT]
Two samples belong together if one follows the other at one fixed distance (under 1 s, within 0.015 s) and one fixed step of pitch in at least 60% of the notes of the rarer one, and in at least 5. A voice's row = the notes of its commonest sample, others added where that one was missed. Sides are joined."""
import sys, csv, collections, numpy as np
def load(f, need=1.5):
    N = collections.defaultdict(list)
    for r in csv.DictReader(open(f), delimiter="\t"):
        if float(r["times_backwards"]) >= need:
            t, s = float(r["seconds"]), int(r["semitone"]); q = N[r["sample"]]
            if not any(abs(t - u) < .05 and s == p for u, p in q[-6:]): q.append((t, s))
    return N
def voices(f, need=1.5):
    N = {k: v for k, v in load(f, need).items() if len(v) >= 5}; par = {k: (k, 0., 0) for k in N}; ks = sorted(N, key=lambda k: -len(N[k])); link = {}
    for a in range(len(ks)):
        for b in range(a + 1, len(ks)):
            A, B = N[ks[a]], N[ks[b]]; c = collections.defaultdict(set)
            for t, s in A:
                for j, (u, p) in enumerate(B):
                    if abs(u - t) < 1: k = int((u - t) // .015); [c[k + e, p - s].add(j) for e in (0, 1)]
            if not c: continue
            m = max(c, key=lambda k: len(c[k])); n = len(c[m])
            if n >= 5 and n >= .6 * len(B): link[ks[b]] = max(link.get(ks[b], (0,)), (n / len(B), ks[a], m[0] * .015, m[1]))
    def root(k):
        d, p = 0., 0
        while k in link: _, q, e, s = link[k]; d += e; p += s; k = q
        return k, d, p
    V = collections.defaultdict(list); mem = collections.defaultdict(list)
    for k in ks: r, d, p = root(k); mem[r].append((k, round(d, 3), p))
    for r, m in mem.items():
        for k, d, p in m:
            for t, s in N[k]:
                x = (t - d, s - p)
                if not any(abs(x[0] - y[0]) < .06 and x[1] == y[1] for y in V[r]): V[r].append(x)
        V[r].sort()
    return dict(V), dict(mem)
if __name__ == "__main__":
    for f in sys.argv[1:]:
        V, mem = voices(f); print(f.split("/")[-1], "voices", len(V), "of samples", sum(map(len, mem.values())))
        for r in sorted(V, key=lambda k: -len(V[k])): c = collections.Counter(s for _, s in V[r]); print("  %s (%s): notes %d, pitches %s" % (r, " ".join(k for k, _, _ in mem[r][1:]), len(V[r]), dict(c.most_common(8))))
