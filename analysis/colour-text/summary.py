"""One line for each video from read.py's tables, and the readings that need the eye.  python3 -I analysis/colour-text/summary.py real.tsv real.txt natural.tsv
Columns: units read, values in the largest; best share of pieces passing in the worse half, the same in shuffled copies A and B; best piece above the limit; best score of the first test."""
import sys, csv, re, collections
R=lambda p:list(csv.DictReader(open(p,encoding="utf-8"),delimiter="\t",quoting=csv.QUOTE_NONE))
r,nat=R(sys.argv[1]),R(sys.argv[3]); S,M="worse half passing","margin of the best piece"; f=lambda x:float(x)
pn=[x for x in nat if x["copy"]=="itself"]; ls=max(f(x[S]) for x in pn); lm=max(f(x[M]) for x in pn); print(f"photographs: at most {ls:.3f} of the pieces pass in the worse half, best piece {lm:.2f} above the limit, first test's score at most {max(f(x['old score']) for x in pn):.2f}")
met=collections.defaultdict(list)
for l in open(sys.argv[2],encoding="utf-8",errors="replace"):
    m=re.match(r"MARK 2 MET ([^|]+) \| ([^|]+) \| (.*?): (\d+) even and (\d+) odd of (\d+) pass.*?; (.*)",l)
    if m:
        w=min(int(m[4])/((int(m[6])+1)//2),int(m[5])/max(1,int(m[6])//2)); met[m[1],m[2]].append((w,m[3],m[7]))
V=collections.OrderedDict()
for x in r: V.setdefault(x["video"],[]).append(x)
print("%d videos or joined series, %d units, %d copies read\n"%(len(V),sum(x["copy"]=="itself" for x in r),len(r)))
print("video | units | values | share passing: itself, A, B | best piece: itself, A, B | first test's score | beyond the photographs | 25% branch of mark 2"); beyond=[]; big=[]
for v,X in V.items():
    b={c:[x for x in X if x["copy"]==c] for c in ("itself","A","B")}; s={c:max(f(x[S]) for x in b[c]) for c in b}; m={c:max(f(x[M]) for x in b[c]) for c in b}
    by=[x for x in b["itself"] if f(x[S])>ls or f(x[M])>lm]; g=[(k[1],q) for k,q0 in met.items() if k[0]==v for q in q0 if q[0]>=.25]
    beyond+=by; big+=[(v,)+t for t in g]; k=lambda t:"-" if t<-90 else "%.2f"%t
    print(v,"|",len(b["itself"]),"|",max(int(x["values"]) for x in b["itself"]),"| %.3f, %.3f, %.3f | %s, %s, %s | %.2f |"%(s["itself"],s["A"],s["B"],k(m["itself"]),k(m["A"]),k(m["B"]),max(f(x["old score"]) for x in b["itself"])),len(by),"|","MET" if g else "-")
print("\nREADINGS BEYOND THE PHOTOGRAPHS, to be read by eye:",len(beyond))
for x in beyond: print(" ",x["video"],"|",x["unit"],"|",x[S],x["reading"],"|",x[M],x["its reading"])
print("\nMET THE 25% BRANCH:"); 
for v in dict.fromkeys(t[0] for t in big): q=max((t for t in big if t[0]==v),key=lambda t:t[2][0]); print(" ",v,"|",q[1],"| %.3f | %s | %s"%q[2])
print("\nLINE ENDS at an even distance of 4 or more:")
for x in r:
    for t in x["rows with even lines"].split("; "):
        m=re.search(r", (\d+) apart",t)
        if m and int(m[1])>=4: print(" ",x["video"],"|",x["unit"],"|",x["copy"],"|",t)
print("\nSHORT MARKS:")
for x in r:
    if x["short marks"]!="-": print(" ",x["video"],"|",x["unit"],"|",x["copy"],"|",x["short marks"])
