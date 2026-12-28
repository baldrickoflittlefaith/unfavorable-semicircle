"""PYTHON -I leads.py WORK : the leads of stage 1 in order, less the nearly empty ones, and as many random pairs. Writes WORK/pairs.tsv and leads.txt"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage1 import *; import random
def spread(q): e = (q*q).sum(1); return float(e.sum()**2/max((e*e).sum(), 1e-9)/len(q))
if __name__ == "__main__":
    W = sys.argv[1]; I = {x[0]: x for x in items()}; F = {}; Q, AU = {}, {}; got = {}; notes = {}; allp = 0
    def f(k):
        if k not in F: F[k] = dict(np.load(f"{W}/f/{k}.npz"))
        return F[k]
    for fn in sorted(glob.glob(W+"/s1_*.tsv")):
        for l in open(fn):
            tag, name, note, js = l.rstrip("\n").split("\t"); k, sd, t0 = tag.split(":")
            if I[k][2] < 15: continue
            allp += 1
            if note: notes[note.split()[0]] = notes.get(note.split()[0], 0)+1; continue
            d = json.loads(js); v = np.array([z[0][0] for z in d.values()]); med = np.median(v); sp = np.median(abs(v-med))*1.48+.01
            for h, zz in d.items():
                o, so = h.split(":")
                if I[o][2] < 15: continue
                for z in zz:
                    one = zz[-1] if zz[-1][1] == 1.0 else None                      # the same place at normal speed fits better: a normal-speed match seen from the side
                    if (z[1] <= 1.026 and z[2] == 0) or (z[1] < 1.12 and 0 <= z[2] <= 2 and one and one[2] == 0 and one[0] >= z[0]) or (o == k and z[1] < 1.12): continue
                    s = (z[0]-med)/sp; p = tuple(sorted((k, o)))
                    got.setdefault(p, []).append((s, z, k, sd, int(t0), o, so)); break
    order = sorted(((max(v), p) for p, v in got.items()), reverse=True); left = {"A nearly empty": 0, "B nearly empty": 0, "B repeats": 0}; out = []; txt = []
    for hi, p in order:
        if sum(x[0] >= hi[0] for x in out) >= 60: break
        for s, z, k, sd, t0, o, so in sorted(got[p], reverse=True)[:4]:
            sc, r, sh, t1 = z; key = (k, sd, t0, r)
            if key not in Q:
                if len(AU) > 150: AU.clear()
                if key[:3] not in AU: a = read(I[k], t0, L, 44100); AU[key[:3]] = a.mean(1) if sd == "" else a[:, 1 if sd == "R" else 0]
                a = AU[key[:3]][:int(L/r*44100)]; Q[key] = spread(feat(power(resample(a, int(len(a)/44100*r*FS)).astype(np.float32)))[:232]) if len(a) > 40000 else 0
            sa = Q[key]; why = "A nearly empty" if sa < .25 else ""
            if not why:
                t = [x for x in f(o) if not x.startswith("on|") and x.split("|")[0] == so and int(x.split("|")[1]) <= t1+.3 and t1 < int(x.split("|")[1])+len(f(o)[x])/HZ][-1]; R = f(o)[t]; j = int(round((t1-int(t.split("|")[1]))*HZ)); b = R[j:j+232]; sb = spread(b); why = "B nearly empty" if sb < .25 else ""
                if not why and len(R) > len(b)+8 and Hay(R, len(b)).best(b, (max(0, j-4), j+5))[0] > .5: why = "B repeats"
            if why: left[why] += 1; continue
            out.append((s, ("lead", k, sd, f"{t0+30/r:.1f}", o, so, f"{t1+30:.1f}", f"{r:.3f}"), f"{s:5.1f}  score {sc:.3f} speed {r:.3f} pitch {sh:+d} after slowing  {I[k][1]} {sd} {t0} s -> {I[o][1]} {so} {t1} s   spread {sa:.2f} {sb:.2f}")); break
    out.sort(reverse=True); txt = [x[2] for x in out[:60]]; out = [x[1] for x in out[:60]]
    kd = tuple(sorted(("638dfa2d", "cd92ddab"))); ex = [p for _, p in order].index(kd) if kd in got else None
    print("pieces searched", allp, "left out before the search", notes, "leads left out", left); print("place of REDLOC and DELOCK in the raw order:", ex, "of", len(order), "; among the 60:", [i for i, x in enumerate(out) if {x[1], x[4]} == set(kd)])
    rnd = random.Random(1); used = {tuple(sorted((x[1], x[4]))) for x in out}; ks = [k for k in I if I[k][2] >= 60 and f(k)]
    while len(out) < 2*len(txt):
        a, b = rnd.sample(ks, 2)
        if tuple(sorted((a, b))) in used: continue
        ka, kb = (rnd.choice([x for x in f(q) if not x.startswith("on|")]) for q in (a, b)); r = np.exp(rnd.uniform(0, np.log(8)))
        ma, mb = (int(x.split("|")[1])+rnd.uniform(.1, .9)*len(f(q)[x])/HZ for x, q in ((ka, a), (kb, b))); out.append(("luck", a, ka.split("|")[0], f"{ma:.1f}", b, kb.split("|")[0], f"{mb:.1f}", f"{r:.3f}"))
    open(W+"/pairs.tsv", "w").write("".join("\t".join(x)+"\n" for x in out)); open(os.path.dirname(os.path.abspath(__file__))+"/leads.txt", "w").write("\n".join(txt)+"\n")
