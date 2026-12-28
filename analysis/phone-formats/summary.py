"""summary.py survey.tsv > summary.txt: which stretches pass which mark of CHECKS.txt."""
import sys, collections
L = [l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; h = L[0]; R = [dict(zip(h, l)) for l in L[1:]]; M = dict(V=.071, S=7.49, G=.439, D=.503, L=.025, P=.6); HM = dict(plain=.579, ulaw=.604, alaw=.164, float=.972)
T = collections.OrderedDict()
for r in R: T.setdefault((r["group"], r["what"], r["id"]), collections.OrderedDict()).setdefault((r["side"], r["start"]), []).append(r)
def hits(rs):
    if rs[0]["G"] == "silent": return None
    f = lambda r, k: float(r[k]); o = []; a = rs[0]
    if f(a, "return") >= .985: return ["STEADY"]
    if f(a, "G") > M["G"] and f(a, "changes") >= 10: o.append("GSM %.2f, period %s, return %s" % (f(a, "G"), a["period"], a["return"]))
    if f(a, "P") < M["P"]: o.append("VOX by spectrum %.2f dB" % f(a, "P"))
    for r in rs:
        w = "at %s (%s)" % (r["rate"], r["how"])
        if f(r, "V") > M["V"] and f(r, "S") > M["S"] and f(r, "nS") >= 20: o.append("VOX V %s S %s %s" % (r["V"], r["S"], w))
        if r["law"] == "plain" and f(r, "r1") > .4 and f(r, "D") > M["D"]: o.append("DWVW D %s %s" % (r["D"], w))
        if f(r, "L") > M["L"]: o.append("spacing %s %s %s" % (r["claw"], r["L"], w))
        if f(r, "H") > HM[r["law"]]: o.append("heights %s %s %s" % (r["law"], r["H"], w))
    return o
C = collections.Counter(); N = collections.Counter()
for (g, w, i), s in T.items():
    N[g] += 1; k = set(); out = []
    for (sd, st), rs in s.items():
        q = hits(rs)
        if q is None: continue
        for x in q: k.add(x.split()[0]); out.append("    %s %s s: %s" % (sd, st, x))
    for x in k: C[g, x] += 1
    print(g, "|", w, "|", i, "|", ", ".join(sorted(k)) or "nothing"); print("\n".join(out[:14])) if out else 0
print("\nsoundtracks:", dict(N)); print("\n".join("%s %s: %d" % (a, b, c) for (a, b), c in sorted(C.items())))
