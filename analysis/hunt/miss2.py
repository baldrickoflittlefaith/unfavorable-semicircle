import sys,numpy as np,collections as C
z=np.load(sys.argv[1]+"/pictures/tab.npz",allow_pickle=True); s=z["season"].astype(int); ch=z["ch"]; rgb=np.rint(z["rgb"]).astype(int); dx,dy,dep=z["dx"].astype(int),z["dy"].astype(int),z["depth"]
A="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
print("depth pct",np.percentile(dep,[1,10,50,90]))
for k in sorted(set(s.tolist())):
    i=np.flatnonzero((s==k)); n=len(i)
    if n<100: continue
    vis=i[dep[i]>12]; c=C.Counter(ch[i].tolist()); q=sum((v/n)**2 for v in c.values())   # chance two draws share a sound
    out=[]
    for nm,j,key in(("dot visible",vis,lambda a:(*rgb[a],dx[a],dy[a])),("dot not visible",np.setdiff1d(i,vis),lambda a:tuple(rgb[a]))):
        g=C.defaultdict(C.Counter)
        for a in j: g[key(a)][ch[a]]+=1
        tot=sum(m*(m-1)//2 for m in (sum(x.values()) for x in g.values())); same=sum(v*(v-1)//2 for x in g.values() for v in x.values()); diff=tot-same
        exp=diff*q/(1-q) if q<1 else float("nan")
        out.append(f"{nm} n={len(j)} same-letter {same} different {diff} expected same {exp:.1f}" + ("" if nm=="dot visible" else f" | if hidden dots differ: true repeats ~{(exp+0)/2500:.1f}"))
    print("season" if k!=99 else "BRILL",k,n,"chance of same sound %.3f"%q,*out,sep=" || ")
