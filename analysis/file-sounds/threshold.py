"""threshold.py WORK : every setting of L and share on the known cases, then the table for each case at the setting given (threshold.py WORK L SHARE)."""
import sys, collections, numpy as np; from judge import *
W = sys.argv[1]; K = [l.rstrip("\n").split("\t") for l in open(W+"/known.tsv")]; D = {c[0]: np.load(f"{W}/m/{c[0]}.npz") for c in K}
def best(i, L, sh): return [(s, t, q) for s in sides(D[i]) for t, Q in tests(D[i], s, L) for q in Q if passes(q, sh)]
if len(sys.argv) == 2:
    for L in (.7, .5, .3):
        for sh in (.1, .2, .3, .5):
            n = collections.defaultdict(lambda: [0, 0]); bad = []
            for c in K:
                b = best(c[0], L, sh); g = c[3].split(" (ours")[0]; g = "file (FORM restored)" if c[0].startswith("restored_form") else g; n[g][0] += bool(b); n[g][1] += 1
                if b and "ordinary" in c[3]: bad.append(c[0])
            one = {w: [c for c in K if any(steady(D[c[0]], s, L, w) for s in sides(D[c[0]]))] for w in (.02, .01, .003)} if sh == .1 else {}
            for w, v in one.items(): print(f'  one width, likeness {L}, within {w}: season 15', sum('season' in c[3] for c in v), '| ordinary:', [(c[0], c[4].split('/')[-1][:20]) for c in v if 'ordinary' in c[3]])
            print(f"likeness {L} share {sh}:", ", ".join(f"{g} {a} of {b}" for g, (a, b) in n.items()), "| ordinary that pass:", bad, flush=True)
else:
    L, sh = map(float, sys.argv[2:])
    for c in K:
        if "voice)" in c[3] and not best(c[0], L, sh): continue
        o = []
        for s in sides(D[c[0]]):
            for t, Q in tests(D[c[0]], s, L):
                q = min(Q, key=lambda q: (q["p"], -q["hits"])); o.append("%s %s: %d of %d fit %d (luck %.1f, wrong rates %d) p %.0e%s"%(s, t, q["hits"], q["n"], q["rate"], q["exp"], q["wrong"], q["p"], " PASS" if passes(q, sh) else ""))
        print(c[0], "|", c[3], "|", c[4].split("/")[-1][:30], "|", "; ".join(o))
