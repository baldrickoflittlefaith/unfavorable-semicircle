"""others_table.py OTHERS.tsv : test D, marks in CHECKS.txt"""
import sys
R = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; B = {}
for r in R:
    if r[4] == "backwards": B[r[0], r[2]] = max(B.get((r[0], r[2]), 0), float(r[5]))
F = sorted(((float(r[5]), B[r[0], r[2]], r) for r in R if r[4] == "forwards"), key=lambda q: -q[0]); name = lambda r: r[0].split("/")[-1][:24]
for v, b, r in F:
    if r[2] == "control": print("control, ours: %.3f at %s s (true %.4f), %s a second, highest backwards %.3f" % (v, r[6], 100000/44100, r[3], b)); break
S = [q for q in F if q[2][2] != "control" and "/ours/" not in q[2][0]]; print("soundtracks compared:", len({q[2][0] for q in S}))
for n in ("SLIM0", "SLIM1"):
    q = [x for x in S if x[2][2] == n]; print(n, "over 0.4:", sum(x[0] > .4 for x in q), "| over 0.4 and 1.5 times backwards:", sum(x[0] > .4 and x[0] > 1.5*x[1] for x in q), "| highest backwards anywhere %.3f" % max(x[1] for x in q))
    for v, b, r in q[:8]: print("   %.3f (backwards %.3f) %s side %s, %s a second, at %s s, %s" % (v, b, name(r), r[1], r[3], r[6], r[7]))
