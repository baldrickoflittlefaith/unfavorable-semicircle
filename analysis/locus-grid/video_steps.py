"""Are the peaks the colour conversion's own steps? A video stores brightness and two colour differences in whole steps; turned back into whole
red, green, blue these make a tilted grid. Its repeats must be whole-number mixes of the three rows below (plus whole numbers).
Reads results/peaks.txt, uses the two standard conversions, nothing fitted."""
import re,numpy as np,itertools,collections
K={}
for n,(kr,kb) in {"601":(.299,.114),"709":(.2126,.0722)}.items():
    kg=1-kr-kb; Y=np.array([kr,kg,kb]); K[n]=np.array([Y*219/255,(np.array([0,0,1])-Y)/(2*(1-kb))*224/255,(np.array([1,0,0])-Y)/(2*(1-kr))*224/255])
T=np.array(list(itertools.product(range(-6,7),repeat=3)))
rows=[]; c=None
for l in open("analysis/locus-grid/results/peaks.txt"):
    if l.startswith("COPY"): c=int(l.split()[1])
    m=re.search(r" k \[(.*?)\]  strength (\d+)  contrast (\d+)",l)
    if m: rows.append((c,np.array(m[1].split(),float),float(m[3])))
print(len(rows),"peaks from",len({r[0] for r in rows}),"copies")
for n,M in K.items():
    g=T@M; g=g-np.round(g); d=[]; seen=collections.defaultdict(set)
    for c,k,s in rows:
        e=np.minimum(np.linalg.norm(g-k,axis=1),np.linalg.norm(g+k,axis=1)); i=np.argmin(e+.0004*np.abs(T).sum(1)); d.append(e[i])
        if e[i]<.004: t=T[i]; t=tuple((t if tuple(t)>tuple(-t) else -t).tolist()); seen[t].add(c)
    big=np.array([s for *_,s in rows])>=200; d=np.array(d)
    print("BT.%s: strong peaks (contrast 200+) within 0.004 of a conversion step: %d of %d; all peaks %d of %d"%(n,(d[big]<.004).sum(),big.sum(),(d<.004).sum(),len(d)))
    vol=min(1,(len(T)*4/3*np.pi*.004**3)); print("   share expected by luck: %.4f"%vol)
    for t,v in sorted(seen.items(),key=lambda x:-len(x[1])): 
        k=np.array(t)@M; k-=np.round(k); print("   steps of brightness, blue, red difference",t,"-> k",k.round(4),"repeat %.2f"%(1/np.linalg.norm(k)),"in copies",sorted(v)) if len(v)>2 else None
# second question: are the strong peaks left over the 4.96 grid, or the grid and the conversion's steps mixed?
G=np.load("analysis/locus-grid/work/G.npy"); M=K["601"]; g1=np.array(list(itertools.product(range(-1,2),repeat=3))); v1=np.array(list(itertools.product(range(-2,3),repeat=3))); n=collections.Counter(); left=[]
for c,k,s in rows:
    if s<200: continue
    near=lambda Q:min(np.linalg.norm(Q-np.round(Q)-k,axis=1).min(),np.linalg.norm(Q-np.round(Q)+k,axis=1).min())<.004
    w="conversion" if near(v1@M) else "grid" if near(g1@G) else "mixed" if near((g1@G)[:,None].repeat(len(v1),1).reshape(-1,3)+np.tile(v1@M,(len(g1),1))) else "neither"; n[w]+=1
    if w=="neither": left.append((c,k.tolist()))
print("strong peaks by kind",dict(n),"neither:",left[:12],"| luck for 'mixed' about %.3f"%(len(g1)*len(v1)*2*4/3*np.pi*.004**3))
