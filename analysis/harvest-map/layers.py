"""1c, second try: HARVEST is a mix, so one place can hold two recordings. python layers.py map.tsv [MIN_S] > layers.txt
Two copies belong to one recording only if a triangle closes: A=B, A=C and B=C, all three found, over at least 5 s in common (distances agree to 0.02 s). Each group is then chained by itself; contradictions inside a group are counted."""
import sys,json,numpy as np; from collections import defaultdict
r=np.loadtxt(sys.argv[1],skiprows=1); mn=float(sys.argv[2]) if len(sys.argv)>2 else 5; r=r[r[:,5]>=mn]; r=r[(r[:,0]<24260)|(r[:,0]>24500)]; n=len(r)
s,e,D,sc=r[:,0],r[:,1],r[:,4],r[:,6]; par=list(range(n))
def F(i):
    while par[i]!=i: par[i]=par[par[i]]; i=par[i]
    return i
tri=0; o=np.argsort(D); Ds=D[o]
for i in range(n):
    # r_i : t -> t+D_i ; r_j : t -> t+D_j ; r_k : t+D_i -> t+D_j
    for j in np.flatnonzero((D>D[i]+.5)&(np.minimum(e,e[i])-np.maximum(s,s[i])>=5)):
        a,b=max(s[i],s[j])+D[i],min(e[i],e[j])+D[i]; x=D[j]-D[i]; lo,hi=np.searchsorted(Ds,(x-.02,x+.02))
        for k in o[lo:hi]:
            if min(e[k],b)-max(s[k],a)>=5: tri+=1; par[F(j)]=F(i); par[F(k)]=F(i)
G=defaultdict(list); [G[F(i)].append(i) for i in range(n)]
print("runs of %.0f s or more: %d (the loop at 24260 to 24500 s left out); triangles %d; groups %d, of these single copies %d"%(mn,n,tri,len(G),sum(len(g)==1 for g in G.values())))
res=[]
for g in G.values():
    off={}; bad=tot=0; pend=sorted(g,key=lambda i:-(e[i]-s[i])); first=True
    # breadth first over intervals: pos known at a time -> spread. Interval list per placement
    pl=[]   # (start,end,pos of start)
    def known(a,b):
        best=None
        for u,v,p in pl:
            ov=min(b,v)-max(a,u)
            if ov>=4 and (best is None or ov>best[0]): best=(ov,p-u)
        return best and best[1]
    q=pend[:]; pl.append((s[q[0]],e[q[0]],0.)); moved=True
    while q and moved:
        moved=False
        for i in q[:]:
            A,B=known(s[i],e[i]),known(s[i]+D[i],e[i]+D[i])
            if A is None and B is None: continue
            if A is not None and B is not None:
                tot+=1; m=(s[i]+D[i]+B)-(s[i]+A); bad+=abs(m)>.03
            c=A if A is not None else B+D[i]          # position = time + c on the first side
            pl.append((s[i],e[i],s[i]+c)); pl.append((s[i]+D[i],e[i]+D[i],s[i]+c)); q.remove(i); moved=True
    pl.sort(); M=[]
    for u,v,p in pl:
        for m in M:
            if abs((p-u)-(m[2]-m[0]))<.05 and u<=m[1]+4 and v>=m[0]-4: 
                nu=min(u,m[0]); m[2]+=nu-m[0]; m[0]=nu; m[1]=max(v,m[1]); break
        else: M.append([u,v,p])
    z=min(m[2] for m in M); L=max(m[2]+m[1]-m[0] for m in M)-z; res.append((L,len(g),bad,tot,len(q),float(np.median(sc[g])),[(m[0],m[1],m[2]-z) for m in sorted(M)]))
res.sort(key=lambda z:-len(z[6])*z[0]); json.dump([[list(map(float,m)) for m in z[6]] for z in res],open("layers.json","w"))
for k,z in enumerate(res):
    if z[1]==1 and k>40: continue
    print("\nRECORDING %s: %.1f s, %d plays, from %d copies, middle score %.2f; contradictions %d of %d, not placed %d"%(chr(65+k) if k<26 else k,z[0],len(z[6]),z[1],z[5],z[2],z[3],z[4]))
    for a,b,p in z[6]: print("   %8.1f to %8.1f  (%5.1f s)  = %7.2f to %7.2f"%(a,b,b-a,p,p+b-a))
