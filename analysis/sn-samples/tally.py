"""tally.py : marks A to D over all match-*.tsv. Prints the matches and the semitone count; writes matches.tsv."""
import os, glob, collections, sys; H = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get("WORK", os.path.join(H, "..", "..", "work", "sn-samples"))
def rows(f):
    by = collections.OrderedDict()
    for l in open(f): a = l.rstrip("\n").split("\t"); by.setdefault(a[0], []).append(dict(i=a[0], k=a[1], c=a[2], t=float(a[3]), d=float(a[4]), fA=float(a[5]), u=float(a[6]), q=float(a[7]), st=float(a[8]), s=float(a[9]), pl=float(a[10]), bk=a[11], bc=a[12], bt=float(a[13]), off=float(a[14]), rev=float(a[15])))
    return by
ALL = []
for a in ("BE", "BR"):
    for b in ("BE", "BR"):
        fs = [f"{H}/match-{a}-{b}.part0.tsv", f"{H}/match-{a}-{b}-control.part0.tsv"]
        if not os.path.exists(fs[0]): continue
        R = rows(fs[0]); C = rows(fs[1]) if os.path.exists(fs[1]) else {}; R = dict(list(R.items())[:100])
        use = {i: r for i, r in R.items() if r[0]["u"] < .5}; cu = {i: r for i, r in C.items() if r[0]["u"] < .5}
        def judge(r):
            ok = [x for x in r if x["s"] >= .5 and x["off"] < x["s"] / 2]; rest = [x["s"] for x in r if x not in ok]; ru = max(rest) if rest else min(x["s"] for x in r)
            return [dict(x, ru=ru) for x in ok if x["s"] >= 1.5 * ru]
        P = [y for r in use.values() for y in judge(r)]; Q = [y for r in cu.values() for y in judge(r)]; top = max([x["s"] for r in cu.values() for x in r], default=0)
        near = [x for r in use.values() for x in r if x["s"] >= .5 and x["off"] < x["s"] / 2]
        print(f"{a} slowed over {b}: {len(R)} sounds, usable {len(use)}; with A and C {len({x['i'] for x in near})}; with A, B, C {len({x['i'] for x in P})} sounds, {len(P)} matches. Comparison: {len(C)} sounds, usable {len(cu)}, best score {top:.2f}, with A, B, C {len({x['i'] for x in Q})}. Above the comparison's best: {sum(x['s'] > top for x in P)} matches")
        for x in Q: print("     comparison pass:", x)
        ALL += [dict(x, pair=a + "-" + b, D=x["s"] > top) for x in P]
ALL.sort(key=lambda x: -x["s"]); open(f"{H}/matches.tsv", "w").write("fast sound\tside\ttime\tlength\tbelow Hz\tslow sound\tside\ttime\tspeed\tsemitones\tscore\tplain\trunner-up\t1% off\tbackwards\tabove comparison\n" + "".join(f"{x['k']}\t{x['c']}\t{x['t']:.3f}\t{x['d']:.3f}\t{x['fA']:.0f}\t{x['bk']}\t{x['bc']}\t{x['bt']:.3f}\t{x['q']:.4f}\t{x['st']:.2f}\t{x['s']:.2f}\t{x['pl']:.2f}\t{x['ru']:.2f}\t{x['off']:.2f}\t{x['rev']:.2f}\t{x['D']}\n" for x in ALL))
for p in ("BE-BE", "BE-BR", "BR-BE", "BR-BR"):
    z = [x["st"] for x in ALL if x["pair"] == p]
    if z: print(p, "within 0.03 of a whole semitone:", sum(abs(v - round(v)) <= .03 for v in z), "of", len(z), "; which:", sorted(collections.Counter(round(v) for v in z if abs(v - round(v)) <= .03).items()))
