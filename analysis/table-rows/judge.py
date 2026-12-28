"""judge.py RESULT.jsonl [TRUTH.tsv]: applies the marks of CHECKS.txt to run.py's records. A soundtrack is listed for each run of neighbouring windows with one row length."""
import sys, json
RUN = 2; ONE = 30
def ok(q):
    """a window passes as 'plain' (many overtones, the same from first to last row) or as 'columns' (some columns stand still and are not empty, others vary) or as 'narrow' (the same for rows of few values, which have few overtones, over 100 rows or more)"""
    if not (q["N"] >= 12 and .04 <= q["m"] < .97 and q["c1"] >= .4*q["m"]): return ""
    if q["Z"] >= 8 and q["H"] >= 4 and q["far"] >= .3 and q["hb"] >= 2.5 and q["q"] >= .2: return "columns"
    if q["N"] >= 100 and q["Z"] >= 8 and q["H"] >= 6 and q["far"] >= .5 and q["hb"] >= 1.8 and q["q"] >= .2: return "narrow"
    return "plain" if q["Z"] >= 12 and q["far"] >= .5 and q["hb"] >= 4 else ""
def runs(R, need=RUN, one=ONE):
    P = sorted((q for q in R if ok(q)), key=lambda q: (q["ch"], q["lv"], q["t"])); G = []
    for q in P:
        for g in reversed(G):
            l = g[-1]
            if l["ch"] != q["ch"] or l["lv"] != q["lv"]: break
            if q["t"]-l["t"] <= 1.6*q["len"] and abs(q["T"]/l["T"]-1) < max(.002, .025/q["N"]):
                if q["t"] > l["t"]: g.append(q)
                break
        else: G.append([q]); continue
        if l["ch"] != q["ch"] or l["lv"] != q["lv"]: G.append([q])
    o = []
    for g in G:
        b = max(g, key=lambda q: q["Z"])
        if len(g) < need and not (b["Z"] >= one and b["hb"] >= 6): continue
        o.append(dict(ch=b["ch"], lv=b["lv"], T=b["T"], n=len(g), a=g[0]["t"], b=g[-1]["t"]+b["len"], best=b, kind=ok(b)))
    return sorted(o, key=lambda z: -z["n"]*z["best"]["Z"])
if __name__ == "__main__":
    tr = {l.split("\t")[0]: l.rstrip().split("\t")[1:] for l in open(sys.argv[2])} if len(sys.argv) > 2 else {}; n = 0; hit = 0; hrs = 0
    for l in open(sys.argv[1]):
        d = json.loads(l); n += 1; hrs += d["sec"]/3600; nm = d["f"].split("/")[-1].rsplit(".", 1)[0]; r = runs(d["R"]); t = tr.get(nm); w = ""
        if t:
            a, b, row, c = map(float, t); T = row/c*1000; whole = lambda v: abs(v-round(v)) < .004*max(1, v) and 1 <= round(v) <= 12; good = [g for g in r if (whole(g["T"]/T) or whole(T/g["T"])) and g["b"] > a and g["a"] < b]; w = f"| table {T:.3f} ms, {a:.1f} to {b:.1f} s: "+("FOUND" if good else "missed")
        hit += bool(r)
        if r or t: print(nm[:44], w, "|", "; ".join(f"{g['ch']} {g['lv']} {g['kind']} T {g['T']:.4f} ms, {g['n']} windows, {g['a']:.1f} to {g['b']:.1f} s (Z {g['best']['Z']:.0f} m {g['best']['m']:.2f} H {g['best']['H']:.0f} q {g['best']['q']:.1f} hb {g['best']['hb']:.0f})" for g in r[:3]) or "nothing listed", f"({len(r)} runs)" if len(r) > 3 else "")
    print(f"{n} sounds, {hrs:.2f} h, listed: {hit}")
