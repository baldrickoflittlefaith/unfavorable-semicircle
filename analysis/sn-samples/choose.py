"""choose.py BE|BR : the examples that stand for the most playing time -> chosen-XX.tsv, and how much of each soundtrack they cover."""
import sys, os, collections; H = os.path.dirname(os.path.abspath(__file__)); s = sys.argv[1]
S = [l.rstrip("\n").split("\t") for l in open(f"{H}/sounds-{s}.tsv")]; E = {l.split("\t")[0]: l for l in open(f"{H}/examples-{s}.tsv")}
t = collections.Counter(); by = collections.defaultdict(collections.Counter); tot = collections.Counter()
for k, c, a, l, g, w in S:
    tot[k] += float(l)
    if g in E: t[g] += float(l); by[k][g] += float(l)
ch = {g for g, _ in t.most_common(400)}
for k in by:
    for g, _ in by[k].most_common(400):
        if sum(x in ch for x in by[k]) >= 15: break
        ch.add(g)
open(f"{H}/chosen-{s}.tsv", "w").write("".join(E[g] for g in E if g in ch))
print(s, len(E), "examples,", len(ch), "chosen, covering %.0f%% of the playing time" % (100 * sum(t[g] for g in ch) / sum(tot.values())))
for k in by: print("  %s: %.0f s of sound (both sides), covered %.0f%%" % (k, tot[k], 100 * sum(v for g, v in by[k].items() if g in ch) / tot[k]))
