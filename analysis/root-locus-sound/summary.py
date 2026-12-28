"""summary.py: reads out/*.tsv, writes summary.txt: for each query and piece, the best soundtrack and the runners-up."""
import collections, glob, os
H = os.path.dirname(os.path.abspath(__file__)); o = open(H+"/summary.txt", "w"); p = lambda *s: print(*s, file=o)
Q = [("ROOT", "LOCUS 12"), ("DELOCK", "REDLOC"), ("LOCK", "RELOCK"), ("BRILL_49999", "BRINE 11"), ("574016", "HARVEST"), ("UPRIGHT", "DELOCK")]
for q, mate in Q:
    D = collections.defaultdict(dict); dur = {}
    for f in glob.glob("%s/out/%s.?.tsv" % (H, q)):
        for l in open(f):
            c = l.rstrip("\n").split("\t"); dur[c[1]] = int(c[3]); v = (float(c[4]), c[2], c[5], c[6], c[7], c[8]); D[c[0]][c[1]] = max(D[c[0]].get(c[1], (0,)), v)
    if not D: continue
    live = {k for d in D.values() for k, v in d.items() if v[0] > 0}; p("== %s: %d soundtracks compared (%d over 4 hours); %d more had too little sound" % (q, len(live), sum(dur[k] > 14000 for k in live), len(dur)-len(live)))
    wins = 0
    for name in sorted(D, key=lambda s: (int(s[0]), s)):
        d = D[name]; r = sorted(((v, k) for k, v in d.items() if k != mate), reverse=True); m = d.get(mate, (0,)); wins += m[0] > r[0][0][0]; lo = [x for x in r if dur[x[1]] > 14000]
        p("piece %s | %s %.3f, start %s s, speed %s, pitch %s, %s | best others: %s | best of the long ones: %s %.3f" % (name, mate, m[0], *(m[2:] if len(m) > 1 else ("-",)*4), ", ".join("%s %.3f" % (k, v[0]) for v, k in r[:4]), lo[0][1], lo[0][0][0]))
    p("%s comes first on %d of %d pieces\n" % (mate, wins, len(D)))
