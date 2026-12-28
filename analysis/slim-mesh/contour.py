"""Test 19. The walk over a full grid of 2^n cells; numbers every inner edge (base cell, direction) in the order Remesh would write its square."""
import sys,itertools; o=sys.argv[1]
import numpy as np
FC=((0,4,0),(1,5,0),(2,6,0),(3,7,0),(0,2,1),(4,6,1),(1,3,1),(5,7,1),(0,1,2),(2,3,2),(4,5,2),(6,7,2))
EC=((0,1,2,3,0),(4,5,6,7,0),(0,4,1,5,1),(2,6,3,7,1),(0,2,4,6,2),(1,3,5,7,2))
FF=(((4,0,0),(5,1,0),(6,2,0),(7,3,0)),((2,0,1),(6,4,1),(3,1,1),(7,5,1)),((1,0,2),(3,2,2),(5,4,2),(7,6,2)))
FE=(((1,4,0,5,1,1),(1,6,2,7,3,1),(0,4,6,0,2,2),(0,5,7,1,3,2)),((0,2,3,0,1,0),(0,6,7,4,5,0),(1,2,0,6,4,2),(1,3,1,7,5,2)),((1,1,0,3,2,0),(1,5,4,7,6,0),(0,1,5,0,4,1),(0,3,7,2,6,1)))
EE=(((3,2,1,0,0),(7,6,5,4,0)),((5,1,4,0,1),(7,3,6,2,1)),((6,4,2,0,2),(7,5,3,1,2)))
OR=((0,0,1,1),(0,1,0,1))
def walk(n):
    N=1<<n; rank=np.full((N,N,N,3),-1,int); k=[0]
    ch=lambda c,s,i:(c[0]+s*(i>>2&1),c[1]+s*(i>>1&1),c[2]+s*(i&1))
    def edge(c,s,d):
        if s==1: b=tuple(min(x[i] for x in c) for i in range(3)); rank[b+(d,)]=k[0]; k[0]+=1; return
        h=s//2
        for m in EE[d]: edge([ch(c[i],h,m[i]) for i in range(4)],h,m[4])
    def face(c,s,d):
        if s==1: return
        h=s//2
        for a,b,e in FF[d]: face([ch(c[0],h,a),ch(c[1],h,b)],h,e)
        for m in FE[d]: edge([ch(c[OR[m[0]][i]],h,m[i+1]) for i in range(4)],h,m[5])
    def cellp(c,s):
        if s==1: return
        h=s//2; q=[ch(c,h,i) for i in range(8)]
        for x in q: cellp(x,h)
        for a,b,d in FC: face([q[a],q[b]],h,d)
        for m in EC: edge([q[i] for i in m[:4]],h,m[4])
    cellp((0,0,0),N); return rank
if __name__=="__main__":
    z=np.load(o+"/patch.npz"); t,p,ax=z["t"],z["p"],z["ax"]; import pickle
    at,cell,orient,tri,L,lab=pickle.load(open(o+"/join.pkl","rb")); i=max(at,key=lambda i:len(at[i])); pos=at[i]
    keep=[n for n in range(len(t)) if L[t[n],1] in pos]; t,p,ax=t[keep],p[keep],ax[keep]; print("triangles with all three corners placed",len(t)); b=np.array([pos[L[x,1]] for x in t]); c=np.array([pos[L[x,2]] for x in t]); lo=np.minimum(np.minimum(p,b),c); hi=np.maximum(np.maximum(p,b),c); d=(ax+1)%3
    assert ((hi-lo)[np.arange(len(t)),d]==0).all()
    rank=walk(6); rng=np.random.default_rng(0); u,v=np.sort(rng.integers(0,len(t),(2,60000)),0); k=u!=v; u,v=u[k],v[k]
    def rev(q,dd): r=rank[q[:,0],q[:,1],q[:,2],dd]; return (r[u]>r[v]).mean()
    res=[]
    for perm in itertools.permutations(range(3)):
        for flip in (0,1):
            q=(hi.max(0)-hi) if flip else (lo-lo.min(0)); q=q[:,perm]; dd=np.array([perm.index(x) for x in range(3)])[d]
            best=(9,)
            for s0 in itertools.product((0,8,16,24),repeat=3):
                cur=list(s0); e0=rev(q+cur,dd)
                for _ in range(3):
                    for a in range(3):
                        for w in range(32): s=cur.copy(); s[a]=w; e=rev(q+s,dd); (e<e0) and (cur:=s,e0:=e) if False else None; 
                        es=[rev(q+[w if j==a else cur[j] for j in range(3)],dd) for w in range(32)]; w=int(np.argmin(es)); cur[a]=w; e0=es[w]
                if e0<best[0]: best=(float(e0),tuple(cur))
            res.append((round(best[0],5),perm,"reversed" if flip else "as built",best[1])); print(res[-1],flush=True)
    res.sort(); print("best",res[0]); s=res[0]; q=(hi.max(0)-hi) if s[2]=="reversed" else (lo-lo.min(0)); q=q[:,s[1]]+s[3]; dd=np.array([s[1].index(x) for x in range(3)])[d]; r=rank[q[:,0],q[:,1],q[:,2],dd]; print("neighbours in the list out of order:",(np.diff(r)<=0).sum(),"of",len(r)-1); m=rng.permutation(len(r)); print("shuffled",(r[m][u]>r[m][v]).mean().round(3)); np.savez(o+"/contour.npz",t=t,r=r,best=np.array(s[3]),mx=hi.max(0),mn=lo.min(0),flip=s[2]=="reversed",perm=s[1])
