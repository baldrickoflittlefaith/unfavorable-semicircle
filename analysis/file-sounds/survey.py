"""survey.py WORK LIST : the fixed marks on every soundtrack -> survey.tsv (one line per soundtrack and side) and a summary."""
import sys, pathlib, warnings, numpy as np; from judge import *
W = pathlib.Path(sys.argv[1]); L, SH, W1 = .3, .1, .003; o = open("survey.tsv", "w"); cls = {}; names = {}
o.write("id\tside\tclass\tseconds heard\tseconds silent\tdifferent tones\tdifferent widths 1 s\tdifferent widths 0.25 s\tbest result of each test\tone width (samples, off, quarter-seconds, of)\tfile\n")
names6 = {l.split("\t")[0]: l.split("\t")[5] for l in open("../sound-files/items.tsv")}; rank = ["silent", "can't judge", "no", "nearly", "one width", "PASS"]
for l in open(sys.argv[2]):
    i, d, c, _, f = l.rstrip("\n").split("\t"); p = W/(i+".npz"); names[i] = (names6.get(i) or f.split("/")[-1])[:60]
    if not p.exists(): cls[i] = "no sound read"; continue
    D = np.load(p); best = "silent"
    for s in sides(D):
        inf = D["info_"+s]; T = list(tests(D, s, L)); R = [(t, min(Q, key=lambda q: (q["p"], -q["hits"])), Q) for t, Q in T]; n = [max(q["n"] for q in Q) for t, Q in T]; one1 = steady(D, s, L, W1)
        ok = any(passes(q, SH) for t, Q in T for q in Q); near = any(passes(q, SH, 3, 1e-3) for t, Q in T for q in Q)
        k = "PASS" if ok else "one width" if one1 else "nearly" if near else "silent" if inf[0] == 0 else "can't judge" if max(n) < 4 else "no"; best = max(best, k, key=rank.index)
        txt = "; ".join("%s %d/%d at %d, luck %.1f, wrong rates %d, chance %.0e%s"%(t, q["hits"], q["n"], q["rate"], q["exp"], q["wrong"], q["p"], (": "+" ".join(str(int(x)) for x in sorted({round(float(44100/v if t == "tones" else v*44100)) for v in q["which"]})[:40])) if q["p"] < 1e-3 else "") for t, q, _ in R)
        o.write("\t".join([i, s, k, str(inf[0]), str(inf[1])]+[str(x) for x in n]+[txt, "%d %+.4f %d %d"%one1 if one1 else "", f])+"\n")
    cls[i] = best
for k in rank[::-1]+["no sound read"]: v = [i for i in cls if cls[i] == k]; print(f"{k}: {len(v)}\n   ", " | ".join(names[i] for i in v[:400]))
