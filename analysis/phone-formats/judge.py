"""judge.py tests.tsv [MARKS] > table.txt: highest value of each detector on the ordinary sounds, set A and B, and how many of the 6 copies (3 files x 2 coders) of each format and speed pass."""
import sys, collections, re
R = [dict(zip(h, l.rstrip("\n").split("\t"))) for h in [open(sys.argv[1]).readline().rstrip("\n").split("\t")] for l in open(sys.argv[1]).readlines()[1:]]
def vals(r):
    f = lambda k: float(r[k]); o = dict(V=f("V"), V_two_halves=f("V2") if f("V") > 0 else 0, S=f("S") if f("nS") >= 20 else 0, G=f("G") if f("changes") >= 10 else 0, D=f("D") if r["law"] == "plain" and f("r1") > .4 else 0, L=f("L"))
    for k in ("plain", "ulaw", "alaw", "float"): o["H_"+k] = f("H") if r["law"] == k else 0
    o["H_plain_white"] = o["H_plain"] if abs(f("r1")) < .4 else 0; return o
def best(rows): v = [vals(r) for r in rows]; return {k: max(x[k] for x in v) for k in v[0]}
if __name__ == "__main__":
    S = collections.defaultdict(list); [S[r["sound"]].append(r) for r in R]; ST = {n for n, v in S.items() if float(v[0]["return"]) >= .985}; print("steady, not judged:", " ".join(sorted(ST)), "\n"); B = {n: best(v) for n, v in S.items() if n not in ST}; K = list(next(iter(B.values()))); M = {}
    for s in "AB":
        N = [n for n in B if n.startswith("no_"+s)]; print("ordinary sounds, set", s, len(N))
        for k in K:
            t = sorted(((B[n][k], n[5:]) for n in N), reverse=True)[:4]
            if s == "A": M[k] = t[0][0]*1.02+.005
            print("  %-14s mark %.3f  passes %d | highest: %s" % (k, M[k], sum(B[n][k] > M[k] for n in N), "; ".join("%.3f %s" % (a, b) for a, b in t)))
    print("\ncopies that pass (of 6), marks from set A\nformat\tspeed\t"+"\t".join(K))
    for f in "vox gsm ulaw alaw dw12 dw16 dw24 u8 s8 i16 i24 i32 f32".split():
        for h in "clear r8000 join5000 held650".split():
            N = [n for n in B if re.match("ours_[a-z]+-%s-%s" % (f, h), n)]; print(f, h, *["%d" % sum(B[n][k] > M[k] for n in N) for k in K], sep="\t")
