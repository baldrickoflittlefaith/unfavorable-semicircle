import sys,pickle; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from collections import Counter,defaultdict
from contour import walk
rank=walk(6); inv=np.zeros((rank.max()+1,4),int); w=np.argwhere(rank>=0); inv[rank[rank>=0]]=w; E=np.eye(3,dtype=int); place=np.load(o+"/place.npy")
def quad(r,s):
    q=inv[r,:3]; a=(inv[r,3]+2)%3; b=(a-1)%3; hi=q+E[a]+E[b]
    A,B,C=(hi,hi-E[b],hi-E[a]) if s==1 else (hi-E[b],hi,q); return [tuple(x.tolist()) for x in (A,B,B+C-A,C)]
def count(place,say=1):
    Q={t:quad(*place[t]) for t in range(len(place)) if place[t,0]>=0}; e=Counter()
    for q in Q.values():
        for i in range(4): e[(q[i],q[(i+1)%4])]+=1
    u=Counter((e[k],e.get((k[1],k[0]),0)) for k in e if k<(k[1],k[0]) or (k[1],k[0]) not in e)
    par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for q in Q.values():
        for x in q[1:]: par[f(x)]=f(q[0])
    V=set(par); pc=Counter(f(x) for x in V); fc=Counter(f(q[0]) for q in Q.values()); ed=Counter(f(k[0]) for k in {tuple(sorted(k)) for k in e})
    if say:
        print("squares",len(Q),"corners",len(V),"sides",len({tuple(sorted(k)) for k in e}),"Euler number",len(V)-len({tuple(sorted(k)) for k in e})+len(Q)); print("sides by uses (one way, other way):",u.most_common()); print("pieces:",[(n,fc[k],pc[k]-ed[k]+fc[k]) for k,n in pc.most_common()],"(corners, squares, Euler number)")
        val=Counter(Counter(x for q in Q.values() for x in q).values()); print("squares at a corner:",sorted(val.items())); print("corners never sent (only as fourth corner):",len(V-{x for q in Q.values() for x in (q[0],q[1],q[3])}))
    return Q,e,V
def main():
    global place
    Q,e,V=count(place)
    gap=[(b,a) for (a,b) in e if e[(a,b)]>e.get((b,a),0)]; print("open sides",gap)
    for t in np.where(place[:,0]<0)[0]:
        lo=place[t-1,0]; hi=place[t+1,0] if t+1<len(place) else len(inv); c=[]
        for r in range(lo+1,hi):
            for s in (1,-1):
                q=quad(r,s); n=sum((q[i],q[(i+1)%4]) in gap for i in range(4)); 
                if n==4: c.append((r,s))
        print("triangle",t,"squares between its neighbours that close the hole:",c); 
        if len(c)==1: place[t]=c[0]
    print("after filling"); Q,e,V=count(place); np.save(o+"/place2.npy",place); k=np.where(place[:,0]>=0)[0]; print("out of order",(np.diff(place[k,0])<=0).sum())
    print("signs (which way round) ",Counter(place[:,1].tolist()),"directions",Counter(inv[place[k,0],3].tolist())); v=np.array(sorted(V)); print("box",v.min(0),v.max(0),"spread",np.sqrt(np.linalg.eigvalsh(np.cov(v.T)))[::-1].round(2)); np.save(o+"/verts.npy",v)
if __name__=="__main__": main()
