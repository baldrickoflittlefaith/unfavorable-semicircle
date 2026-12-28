"""seven.py [WIDTH old|new] : season 7 was started twice. 7a and 7b are matched by their colours in order (best chain: a match counts by how rare its colour is, a skipped video costs 1.5 bits; no rows used. A first version without costs drifted, 164 matches against 131 to 140 shuffled, and was replaced).
Where 7a holds a video between two matched neighbours that 7b does not, 7b lost it: gaps known without rows. Compared with the gaps a layout puts there."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
a,_,_=season('7a'); b,_,_=season('7b'); b=b[:600]; n,m=len(a),len(b)
def chain(a,b,tol=6.):
    d=abs(a[:,None]-b[None]).max(2); s=np.where(d<=tol,-np.log2(np.maximum(1,(d<=tol).sum(1))/len(b))[:,None],-99.); D=np.zeros((len(a)+1,len(b)+1)); c=1.5; F=np.arange(len(b)+1)*c
    for i in range(1,len(a)+1):
        v=np.r_[D[i-1,0]-c,np.maximum(D[i-1,1:]-c,D[i-1,:-1]+s[i-1])]; D[i]=np.maximum.accumulate(v+F)-F
    j=int(D[-1].argmax()); i=len(a); P=[]; chain.score=D[-1].max()
    while i and j:
        if np.isclose(D[i,j],D[i-1,j-1]+s[i-1,j-1]): i-=1;j-=1;P.append((i,j))
        elif np.isclose(D[i,j],D[i-1,j]-c): i-=1
        else: j-=1
    return P[::-1]
p=np.array(chain(a,b)); sc=chain.score; rng=np.random.default_rng(1); c=[]
for _ in range(20): q=chain(a[rng.permutation(n)],b); c.append(len(q)); c[-1]=(chain.score,len(q))
c=np.array(c); print(f'7a has {n} videos; in one chain with the first {m} of 7b: {len(p)}, score {sc:.0f} bits; with 7a shuffled {c[:,1].min():.0f} to {c[:,1].max():.0f}, score {c[:,0].min():.0f} to {c[:,0].max():.0f}')
i,j=p[:,0],p[:,1]; off=j-i; print('offset (7b minus 7a) along the chain, every 10th:',off[::10].tolist())
da,db=np.diff(i)-1,np.diff(j)-1; print(f'between matched neighbours: only 7a holds {da.sum()}, only 7b holds {db.sum()}; clean places (one side holds none): lost by 7b {((da>0)&(db==0)).sum()}, lost by 7a {((db>0)&(da==0)).sum()}')
if len(sys.argv)>1:
    z=np.load(f'{TMP}/layout-7b-{sys.argv[1]}{"-old" if sys.argv[2]=="old" else ""}.npz'); q=z['pos'].astype(int); g=np.diff(q)-1; got=np.array([g[u:v].sum() for u,v in zip(j,j[1:])]); need=np.maximum(da-db,0)
    print(f'layout {sys.argv[1]} {sys.argv[2]}: it places {got.sum()} lost ones in this stretch; 7a proves {need.sum()} at {(need>0).sum()} places; the layout has a gap at {((need>0)&(got>0)).sum()} of them, and at {((need==0)&(got>0)).sum()} of the {(need==0).sum()} other steps')
    near=np.array([got[max(0,k-3):k+4].sum() for k in range(len(got))]); f=need>0; r=[(near[(np.flatnonzero(f)+s)%len(near)]>0).mean() for s in range(10,len(near)-10)]; print(f'a gap within three steps: {(near[f]>0).mean():.0%}; the same places moved along the chain: {np.mean(r):.0%} (as high in {np.mean(np.array(r)>=(near[f]>0).mean()):.0%})')
