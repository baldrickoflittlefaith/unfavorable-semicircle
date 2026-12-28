import csv,re,collections as C,datetime as D,math
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
T={r["youtube_id"]:r for r in csv.DictReader(open("retranscribed.csv",encoding="utf-8"))}
V=[]
for m in csv.reader(l for l in open("original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(m)>=8: V.append((int(m[1]),int(m[2]),T[re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]]["transcript"]))
f=lambda t:D.datetime.fromtimestamp(t,D.timezone.utc).strftime("%b %d %H:%M")
G=C.defaultdict(list); [G[s].append((t,x)) for s,t,x in V]
G["7a"]=G[7][:270]; G["7b"]=G[7][270:]; 
for k,v in G.items():
    c=C.Counter(x for _,x in v); full=c[AL]; one=sum(c[a] for a in AL); used="".join(a for a in AL if c[a]); g=sorted(b[0]-a[0] for a,b in zip(v,v[1:])) or [0]
    print(k,len(v),f(v[0][0]),"->",f(v[-1][0]),"median gap s",g[len(g)//2],"chars",len(used),used if len(used)<12 else "","full recitations",full,"%.2f%%"%(100*full/len(v)),"other",len(v)-one-full)
F=[x for s,_,x in V[:] if s in(2,3,4,5,8,11,13,14,16)]+[x for _,x in G["7b"]]; n=len(F);k=F.count(AL); print("36-char seasons",n,"full",k,"expected 1/37",round(n/37,1),"z",round((k-n/37)/math.sqrt(n/37*36/37),2))
B=[r["transcript"] for r in T.values() if re.fullmatch(r"♐BRILL \d+",r["title"])]; n=len(B);k=B.count("ABC"); print("BRILL",n,"ABC",k,"expected",round(n/37,1),"z",round((k-n/37)/math.sqrt(n/37*36/37),2))
s="".join(x if len(x)==1 else "#" for _,x in G[7]); print("s7 switch",s[255:300],f(G[7][269][0]),f(G[7][270][0]))
for a in(6,9,10,"7a"): c=C.Counter(x for _,x in G[a]); print(a,dict(c))
