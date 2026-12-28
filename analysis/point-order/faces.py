"""The order in which dual contouring lists its faces (tables cellProcFaceMask, cellProcEdgeMask, faceProcFaceMask, faceProcEdgeMask in Blender 2.79's octree.cpp),
against plain box order. Each point is given to its nearest edge of the finest grid, because every face crosses one such edge."""
import sys; sys.path.insert(0,"analysis/point-order")
from cube import *
def edges(u,D):
    """nearest grid edge: direction it runs in, and its whole-number place"""
    n=2**D; r=np.round(u); q=(u-r)**2; d=np.argmin(np.stack([q[:,1]+q[:,2],q[:,0]+q[:,2],q[:,0]+q[:,1]],1),1); x=r.clip(1,n-1); f=np.floor(u).clip(0,n-1); i=np.arange(len(u)); x[i,d]=f[i,d]; return d,x.astype(np.int64)
def listing(u,D,planes=(0,1,2)):
    d,x=edges(u,D); n=len(u); i=np.arange(n); st=np.zeros(n,int); p=np.zeros(n,int); k=np.zeros(n,np.int64); rank=np.argsort(planes)   # st 0 cell, 1 face, 2 edge
    for l in range(D):
        size=2**(D-l); h=size//2; m=x%size; b=(m>=h).astype(int); on=(m==h); on[i,d]=False; a0,b0,c0=b.T; new=np.zeros(n,np.int64); st2,p2=st.copy(),p.copy()
        sub=np.where(p==0,2*b0+c0,np.where(p==1,a0+2*c0,2*a0+b0))
        cell=st==0; no=on.sum(1); g=cell&(no==0); new[g]=(4*a0+2*b0+c0)[g]
        g=cell&(no==1); pl=on.argmax(1); s2=np.where(pl==0,2*b0+c0,np.where(pl==1,a0+2*c0,2*a0+b0)); new[g]=(8+4*rank[pl]+s2)[g]; st2[g]=1; p2[g]=pl[g]
        g=cell&(no==2); new[g]=(20+2*d+b[i,d])[g]; st2[g]=2
        face=st==1; on2=on.copy(); on2[i,p]=False; mid=on2.any(1); g=face&~mid; new[g]=sub[g]
        g=face&mid; q=3-p-d; rk=(d>np.where(q==d,9,q)).astype(int); rk=np.array([[0,0,1],[0,0,1],[0,1,0]])[p,d]; new[g]=(4+2*rk+b[i,d])[g]; st2[g]=2
        g=st==2; new[g]=b[i,d][g]
        k=k<<5|new; st,p=st2,p2
    return k
CUBE={"dual":((124.05,127.8,60.82),251.3),"locus-piece":((-97.69,120.39,-103.33),158.1),"fend-rest":((127.69,127.44,98.19),284.)}
if __name__=="__main__":
    for n,Ds in (("locus-piece",(5,)),("dual",(5,6,7,8)),("fend-rest",(5,6,7,8))):
        Q=load(n)@frame(n).T; c,s=CUBE[n]; c=np.array(c); U=orient((Q-(c-s/2))/s,*WAY[n]); k=morton(U,1); N=len(k); last=int(sum(np.bincount(k,minlength=8)[:8])); 
        m=np.array([np.bincount(k[i:i+50],minlength=8).argmax() for i in range(0,N-49,50)]); t0=(np.nonzero(np.diff(m)<-4)[0][0]+1)*50 if n!="fend-rest" and (np.diff(m)<-2).any() else N
        far=np.abs(U-.5).min(1)*s
        if n!="fend-rest":
            i7=np.nonzero(m==7)[0]; t0=(i7[0]+np.nonzero(m[i7[0]:]!=7)[0][0])*50; w=4.94; print(n,"tail from",t0,"=",N-t0,"points | within %.2f levels of a middle plane: tail %.3f, the rest %.3f | within 2 levels: %.3f, %.3f"%(w,(far[t0:]<w).mean(),(far[:t0]<w).mean(),(far[t0:]<2).mean(),(far[:t0]<2).mean()))
        g=np.linspace(0,N-1,min(100000,N)).astype(int); I=pairs(len(g))
        for D in Ds:
            u=U[g]*2**D; print("  ",n,"%d halvings, cell %.2f: plain boxes %.4f | faces, as documented %.4f | other plane orders"%(D,s/2**D,bad(morton(U[g],D),I),bad(listing(u,D),I)),[("".join("abc"[z] for z in pl),round(bad(listing(u,D,pl),I),4)) for pl in itertools.permutations(range(3)) if pl!=(0,1,2)],flush=True)
