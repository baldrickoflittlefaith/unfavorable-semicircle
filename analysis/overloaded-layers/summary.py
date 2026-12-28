"""python3 summary.py > summary.txt : how many stretches pass, by soundtrack; HARVEST with and without the long recording"""
import os,collections
D=os.path.dirname(os.path.abspath(__file__))+"/"; P=[(float(q[1]),float(q[2])) for q in (l.split("\t") for l in open(D+"../harvest-elsewhere/plays.tsv")) if q[0]=="long"]
for n in ("jalv","fold","rapid","harvest","dual0_0","dual0_minus","dual9_0"):
    R=[l.rstrip("\n").split("\t") for l in open(D+"heights-%s.tsv"%n)][1:]; G={"all":R}
    if n=="harvest": inn=lambda t,w:any(a<=t and t+w<=b for a,b in P); out=lambda t,w:all(t+w<=a or t>=b for a,b in P); w={"H":2,"S":2,"T":20}; G={"with the long recording":[r for r in R if inn(float(r[1]),w[r[0]])],"without it":[r for r in R if out(float(r[1]),w[r[0]])]}
    for g,r in G.items():
        for k in "HST":
            c=collections.Counter(q[2] for q in r if q[0]==k); t=sum(c.values()); print("%-12s %-24s rule %s: %4d stretches; heights %s"%(n,g,k,t,", ".join("%s: %.1f%%"%("none" if a=="0" else a,100*b/t) for a,b in sorted(c.items()))))
    if n=="harvest":
        for g,r in G.items():
            for k in "234":
                v=[list(map(float,q[3].split())) for q in r if q[0]=="H" and q[2]==k]
                if v: print("   %s, k=%s, middle values of the heights:"%(g,k)," ".join("%.2f"%sorted(u[i] for u in v)[len(v)//2] for i in range(int(k))))
        c=collections.Counter(round(float(q[7])) for q in R if q[0]=="T" and q[2]!="0"); print("   clocks of rule T:",c.most_common(6))
