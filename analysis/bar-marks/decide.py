"""Name the cause by the rule in CHECKS.txt.   PY -B analysis/bar-marks/decide.py > analysis/bar-marks/decide.txt"""
import json,sys,numpy as np; D="analysis/bar-marks/"
P=[(p,z) for p in range(1,8) for z in range(p+1,9)]; gap=np.array([z-p for p,z in P]); load=lambda f:[json.loads(l) for l in open(D+f) if l.startswith("{")]
def calibration(rows): g=np.array([r["grid"] for r in rows]); m=g.mean(0); v=g.var(0,ddof=1); s=np.sqrt(np.array([v[gap==d].mean() for d in gap])); return m,s
def name(r,cal,fine=False):
    m,s=cal; x=np.array(r["grid"])-m; z=x/s; e1,e2,e3=x[gap==1].mean(),x[gap==2].mean(),x[gap>2].mean(); info=dict(z1=z[gap==1].mean(),z2=z[gap>1].mean(),top=z.max(),e1=e1,e2=e2,e3=e3)
    if r["later"]>5*max(r["err"],.2) and r["later"]>=.25*r["far"]: return "C",info
    if z[gap==1].mean()<6/7**.5 and z[gap>1].mean()<6/21**.5 and z.max()<4: return ("N" if fine else "D"),info
    q=(gap>1)&(gap<5); best=9
    for b in range(2,8):                                     # border between place b and b + 1
        ac=np.array([p<=b<z0 for p,z0 in P])&q; one=~ac&q
        if one.sum()>2 and x[one].mean()>0: best=min(best,x[ac].mean()/x[one].mean())
    info["border"]=best
    if best<.15 and z[q].mean()>2: return "B",info
    if e1>0 and e2<.45*e1 and e3<.15*e1: return "A",info
    return "E",info
if __name__=="__main__":
    cal={k:calibration(load(f"control-{k}-calib.txt")) for k in("rate","belt")}; f0=lambda i:" ".join(f"{a} {b:.2f}" for a,b in i.items())
    for part in sys.argv[1:]:
        T={}
        for k in("rate","belt"):
            for r in load(f"control-{k}-{part}.txt"):
                if r["cause"]=="N": c0=(np.zeros(28),np.full(28,1.5))
                n,i=name(r,cal[k] if r["cause"]!="N" else c0,r["cause"]=="N"); T.setdefault(r["cause"],[]).append(n); print(f"{part} {k} true {r['cause']} ({r['strength']}): named {n} | {f0(i)}")
        print(); [print(f"{part}: cause {c}: right {v.count(c)} of {len(v)}, named",v) for c,v in sorted(T.items())]
        if part=="count":
            print("\nreal series by the same rule, and their links against the calibration mean (twofold limit)"); NM=("L","far","half","inside","across","pieces","bars")
            for r in load("real.txt"):
                k={"rate":"rate","belt, sets 22,001 to 38,500 as the own videos":"belt","belt":"belt","brother compressed as rate":"rate","brother compressed as belt":"belt"}.get(r["kind"])
                if not k: continue
                n,i=name(r,cal[k]); C=load(f"control-{k}-calib.txt"); print(f"{r['kind']}: named {n} | {f0(i)}"); [print(f"    {q}: here {r[q]}, calibration {np.round(np.mean([c[q] for c in C],0),2).tolist()}, ratio {np.round(np.array(r[q])/np.mean([c[q] for c in C],0),2).tolist()}") for q in NM]
