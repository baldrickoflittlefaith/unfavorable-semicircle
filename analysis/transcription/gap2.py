import csv,re,collections as C,datetime as D,numpy as np
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
T={r["youtube_id"]:r for r in csv.DictReader(open("retranscribed.csv",encoding="utf-8"))}
man=[r for r in csv.reader(l for l in open("original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")) if len(r)>=8]
S=C.defaultdict(list)
for m in man: S[m[1]].append((int(m[2]),tuple(map(int,m[3:6])),T[re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]]))
def chi(s,al): c=C.Counter(x for x in s if x in al); n=sum(c.values()); return round(sum((c[a]-n/len(al))**2/(n/len(al)) for a in al)),"df",len(al)-1
one=lambda v:[r["transcript"] for _,_,r in v if len(r["transcript"])==1]
s7=one(S["07"]); print("s07 per 300: 0/1 share, chi",[(i,round(sum(c in"01" for c in s7[i:i+300])/300,2)) for i in range(0,len(s7),300)])
runs=[(m.start(),len(m[0]),m[0][:70]) for m in re.finditer(r"[01]{8,}","".join(s7))]; print("0/1 runs",runs[:8])
ru=[(m.start(),len(m[0]),m[0][:60]) for m in re.finditer(r"([A-Z0-9]{1,40}?)\1{3,}","".join(s7))]; print("repeats",ru[:8]); print("excluding runs")
t=re.sub(r"[01]{8,}","","".join(s7)); print(len(t),chi(t,AL))
s=one(S["17"]); print("s17",C.Counter(s).most_common(12),chi(s,"0123456789"))
for k in("18","19","20","24","25","26","15"): print(k,D.datetime.fromtimestamp(S[k][0][0],D.timezone.utc),[ (r["title"],r["transcript"],r["old_transcript"]) for _,_,r in S[k] if any(c in AL for c in r["transcript"]) and len(r["transcript"])<30 and r["transcript"].upper()!=r["transcript"].lower()][:14] if k in("20",) else "".join(one(S[k])))
old=C.Counter(r["old_transcript"] for r in T.values() if r["title"].startswith("♐BRILL") and len(r["old_transcript"])==1); new=C.Counter(r["transcript"] for r in T.values() if r["title"].startswith("♐BRILL") and r["old_transcript"] and len(r["transcript"])==1)
f=lambda c:round(sum((c[a]-sum(c.values())/36)**2/(sum(c.values())/36) for a in AL)); print("BRILL same videos chi old",f(old),"new",f(new),"n",sum(old.values()),sum(new.values()))
for k in("04","05","07","16","17","10"):
    v=[(c,r["transcript"]) for _,c,r in S[k] if len(r["transcript"])==1]; X=np.array([c for c,_ in v],float); y=np.array([AL.index(a) for _,a in v])
    def F(y): g=[X[y==i] for i in set(y)]; b=sum(len(a)*((a.mean(0)-X.mean(0))**2) for a in g)/(len(g)-1); w=sum(((a-a.mean(0))**2).sum(0) for a in g)/(len(X)-len(g)); return (b/w).round(2)
    print("colour~letter F",k,F(y),"mean colour",X.mean(0).round())
ti=C.Counter(r["title"] for v in S.values() for _,_,r in v); d=[t for t,n in ti.items() if n>1]; q=C.defaultdict(list); [q[r["title"]].append((k,r["transcript"])) for k,v in S.items() for _,_,r in v]
sm=[q[t] for t in d]; print("repeated titles",len(d),"same season",sum(len({a for a,_ in x})<len(x) for x in sm),"same transcript",sum(len({b for _,b in x})==1 for x in sm),sm[:4])
nums=np.array([int(t[1:]) for t in ti]); print("title digits lengths",C.Counter(len(str(n)) for n in nums)); print("expected repeats if random up to 1e6",round(48259**2/2e6))
