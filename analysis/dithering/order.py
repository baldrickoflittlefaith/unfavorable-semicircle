"Order of steps: DUAL's points and the grid in GOLDEN; pure colours in HARVEST's two top left pictures."
from neigh import *
d=np.concatenate([np.fromfile("viewer/composites/series/dual-%d.rgb"%i,np.uint8).reshape(-1,3) for i in range(10)]).astype(int); N=769*769
D=d[np.minimum(np.arange(N)*2+1,len(d)-1)].reshape(769,769,3); g=G.astype(int)
c=(g[...,0]<<16)|(g[...,1]<<8)|g[...,2]; u,i,n=np.unique(c,return_inverse=True,return_counts=True); rare=n[i.reshape(c.shape)]<=5
hit=rare&(np.abs(g-D).max(2)<=6)&(g.max(2)>24)
for k,(y0,y1,x0,x1) in {"TL":(0,376,0,384),"TR":(0,376,386,769),"BL":(386,674,0,384),"BR":(386,674,386,769),"strip":(676,769,0,769)}.items():
    y,x=np.where(hit[y0:y1,x0:x1]);y=y+y0;x=x+x0; print("GOLDEN",k,"DUAL points",len(y),"at (row, column) even/odd:",[[int(((y%2==a)&(x%2==b)).sum()) for b in (0,1)] for a in (0,1)])
y,x=np.where(hit); 
for p in (3,4,5,6,8): print("  by row mod",p,np.bincount(y%p,minlength=p).tolist(),"column",np.bincount(x%p,minlength=p).tolist())
w=H7[138:320,0:373].astype(int);l=w.max(2)>40
for k,q in (("grid",w[1::2,1::2]),("other",w[::2,::2])):
    v=q[q.max(1 if q.ndim==2 else 2)>40]; print("HARVEST top left,",k,"picture: pure colours %.3f, greys and white %.3f"%((np.minimum(v,255-v).max(1)<=25).mean(),(np.ptp(v,1)<=12).mean()))
o=rare&~hit&(g.max(2)>24); par=lambda q:[[int(q[a::2,b::2].sum()) for b in (0,1)] for a in (0,1)]
print("other rare colours, at (row, column) even/odd, whole picture:",par(o),"below row 386:",par(np.where(np.arange(769)[:,None]>=386,o,False)))
r=np.random.default_rng(2);S=[par(rare&(g.max(2)>24)&(np.abs(g-np.roll(D.reshape(-1,3),int(k),0).reshape(D.shape)).max(2)<=6)) for k in r.integers(5000,N-5000,200)]
print("DUAL slid by 200 random amounts: hits on average",np.mean(S,0).round(1).tolist(),"all four together",np.mean([np.sum(s) for s in S]).round(1))
