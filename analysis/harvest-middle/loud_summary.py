import collections,sys
NM={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:40] for l in open("list.tsv")}
R=[(k,c,g,p,d,float(s),float(t),float(q)) for k,c,g,p,d,s,t,q in (l.rstrip("\n").split("\t") for l in open("loud.tsv"))]; HV="f37feab9"
for nm in ("mid","early","late"):
    U=[r for r in R if r[3].startswith(nm)]; print(nm,"soundtracks",len({r[0] for r in U}))
    for d in "fb":
        v=sorted((r for r in U if r[4]==d and r[0]!=HV),key=lambda r:-r[5])[:4]; print("  best",d,"elsewhere:",[(round(r[5],3),NM[r[0]][:26],r[2],r[3],r[6],r[7]) for r in v]); h=sorted((r for r in U if r[4]==d and r[0]==HV),key=lambda r:-r[5])[:3]; print("     in HARVEST:",[(round(r[5],3),r[2],r[3],r[6],r[7]) for r in h])
    G=collections.defaultdict(list)
    for r in U: G[r[0],r[1],r[2],r[4]].append((float(r[3].split("@")[1]),r[6],r[7],r[5]))
    o=[]
    for g,v in G.items():
        s=1 if g[3]=="f" else -1; b=max(([u for u in v if abs(u[2]/w[2]-1)<.021 and abs((u[1]-w[1])-s*(u[0]-w[0])/w[2])<1+.02*abs(u[0]-w[0])/w[2]] for w in v),key=len); o.append((len(b),g,len(v),b))
    for d in "fb": print("  pieces on one line",d,sorted(collections.Counter(x[0] for x in o if x[1][3]==d).items()))
    for x in sorted(o,key=lambda x:(-x[0],-sum(u[3] for u in x[3])))[:4]: print("    %d of %d"%(x[0],x[2]),NM[x[1][0]],x[1][1:],[(a,b,round(c,2),round(e,2)) for a,b,c,e in x[3]])
