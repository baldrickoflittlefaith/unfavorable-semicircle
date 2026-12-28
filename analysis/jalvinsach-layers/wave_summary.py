"""python wave_summary.py WORK > known.txt : best scores of A and B against every soundtrack, forwards and backwards, and neighbours in line"""
import sys,collections
W=sys.argv[1]+"/"; nm={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:40] for l in open(W+"lw/list.tsv")}
for s in "AB":
    R=[l.rstrip("\n").split("\t") for l in open(W+"wave_%s.tsv"%s) if l[0]!="#"]; done=len({r[0] for r in R}); by=collections.defaultdict(list)
    for r in R: by[r[2],r[3]].append(r)
    print("sound %s: %d soundtracks compared"%(s,done))
    for (st,q),v in sorted(by.items(),key=lambda t:(t[0][0],float(t[0][1]))):
        f=sorted((r for r in v if r[5]=="0"),key=lambda r:-abs(float(r[6]))); b=max(abs(float(r[6])) for r in v if r[5]=="1"); g=[r for r in f if abs(float(r[6]))>1.3*b]; line=0
        k=collections.defaultdict(list)
        for r in g: k[r[0],r[1]].append((float(r[4]),float(r[7])))
        for c in k.values(): c=sorted(set(c)); line+=sum(1 for x,y in zip(c,c[1:]) if abs((y[1]-x[1])-(y[0]-x[0])*float(q))<.05)
        print("  range %s, slowed by %s: highest %.3f (%s at %.1f s), next %.3f; backwards highest %.3f; pieces over 1.3 times that: %d, neighbours in line %d"%(st[0],q,abs(float(f[0][6])),nm[f[0][0]],float(f[0][7]),abs(float(f[1][6])),b,len(g),line))
