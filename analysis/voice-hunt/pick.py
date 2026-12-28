"""pick.py PREFIX-windows.tsv.gz N OUT.tsv: up to 2 best windows per soundtrack (lowest tail, score >= .12, no known clip inside), N in all, each raw and noise-reduced"""
import sys,gzip,collections
R=[l.rstrip("\n").split("\t") for l in gzip.open(sys.argv[1],"rt").readlines()[1:]]; R=[r for r in R if float(r[7])>=.12 and not r[13] and "BRILL 5" not in r[1]]; R.sort(key=lambda r:(float(r[12]),-float(r[7]))); c=collections.Counter(); seen=set(); n=0
with open(sys.argv[3],"w") as o:
    for r in R:
        k=(r[0],r[2],r[6])
        if c[r[0]]>=2 or k in seen: continue
        c[r[0]]+=1; seen.add(k); n+=1
        for d in (0,1): o.write("\t".join((r[0],r[3],r[2],"1" if r[4]=="rev" else "0",str(d),r[6],"10",r[7],r[12],r[1]))+"\n")
        if n>=int(sys.argv[2]): break
