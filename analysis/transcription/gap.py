import csv,re,collections as C
R=list(csv.DictReader(open("retranscribed.csv",encoding="utf-8")))
man=[r for r in csv.reader(l for l in open("original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")) if len(r)>=8]
vid=lambda r:re.sub(r"(\.f\d+)?\.\w+$","",r[7])[-11:]
T={r["youtube_id"]:r for r in R}
print("sample rows",man[0],man[1],man[-1],sep="\n")
for k in range(len(man[0])):
    v=[r[k] for r in man]; print("col",k,"distinct",len(set(v)),"blank",sum(not x.strip() for x in v),"ex",v[1:4])
br=[r for r in R if r["title"].startswith("♐BRILL")]; ids=[vid(m) for m in man]; un=[T[i] for i in ids]
one=lambda r:len(r["transcript"])==1
for n,s in(("unnamed",un),("brill",br)):
    c=C.Counter(r["transcript"] for r in s if one(r)); print(n,len(s),"single",sum(c.values()),"status",C.Counter(r["status"] for r in s),"\n counts",sorted(c.items(),key=lambda x:-x[1])); print(" other",C.Counter(r["transcript"] or "(none)" for r in s if not one(r)).most_common(14))
print("brill titles",[r["title"] for r in br[:3]],[r["title"] for r in br[-3:]])
N=C.Counter(int(m[1]) for r in br if (m:=re.search(r"BRILL\s*(\d+)$",r["title"]))); print("brill numbered",sum(N.values()),"distinct",len(N),"min/max",min(N,default=0),max(N,default=0),"missing",len(set(range(min(N),max(N)+1))-set(N)) if N else "", "unnumbered",[r["title"] for r in br if not re.search(r"BRILL\s*\d+$",r["title"])][:8])
mi=sorted(set(range(min(N),max(N)+1))-set(N)); runs=[];
for i in mi:
    if runs and i==runs[-1][1]+1: runs[-1][1]=i
    else: runs.append([i,i])
print("missing runs",len(runs),sorted(runs,key=lambda r:r[0]-r[1])[:8])
U=[int(m[1]) for r in un if (m:=re.fullmatch(r"♐(\d+)",r["title"]))]; print("unnamed numeric",len(U),"distinct",len(set(U)),min(U),max(U))
for f in("nil.txt","point.txt"): s=open(f).read().strip(); print(f,len(s),sorted(C.Counter(s).items(),key=lambda x:-x[1])[:40])

import numpy as np, datetime as D
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
ts=[int(m[2]) for m in man]; print("time order ok",ts==sorted(ts),"dates",*(D.datetime.fromtimestamp(t,D.timezone.utc).date() for t in(min(ts),max(ts))),"videos sharing a second with another",sum(v for v in C.Counter(ts).values() if v>1))
S=C.defaultdict(list)
for m,r in zip(man,un): S[m[1]].append(r)
for k,v in S.items(): print("season",k,len(v),"single",sum(map(one,v)),dict(C.Counter(r["transcript"] if not one(r) else "0/1" if r["transcript"] in "01" else "char" for r in v).most_common(5)))
num=lambda r:re.search(r"BRILL\s*(\d+)$",r["title"])
brs=sorted([r for r in br if num(r)],key=lambda r:int(num(r)[1]))
rng=np.random.default_rng(1)
def test(name,s,al=AL):
    s=[AL.index(c) for c in s if c in al]; a=np.array(s); n=len(a)
    if n<200: return
    c=np.bincount(a,minlength=36)[[AL.index(x) for x in al]]; e=n/len(al); chi=((c-e)**2/e).sum()
    rep=[(a[l:]==a[:-l]).mean() for l in range(1,2001) if l<n//2]; p=(c/n)@(c/n); z=(np.array(rep)-p)*np.sqrt(n/(p*(1-p)))
    def bi(b):
        t=np.bincount(b[:-1]*36+b[1:],minlength=1296); return ((t-t.mean())**2).sum()
    b0=bi(a); sh=[bi(rng.permutation(a)) for _ in range(100)]
    print(name,"n",n,"chi2 vs uniform",round(chi),"df",len(al)-1,"| lag-1 z",round(z[0],1),"max lag z",round(z.max(),1),"at",int(z.argmax())+1,"| pair z",round((b0-np.mean(sh))/np.std(sh),1))
ch=lambda v:"".join(r["transcript"] if one(r) else "" for r in v)
for k,v in S.items(): 
    s=ch(v); s and test("season "+k+(" 01-only" if set(s)<=set("01") else ""),s,"01" if set(s)<=set("01") else AL)
test("BRILL",ch(brs)); test("NIL",open("nil.txt").read()); test("POINT",open("point.txt").read())
