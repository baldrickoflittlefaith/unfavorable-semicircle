#!/usr/bin/env python3
"""Closed black boxes in CAB, symmetry, 177,773 simple formulas. python3 -I 7d_cab_boxes_and_formulas.py DATA_FOLDER"""
import numpy as np,sys,itertools
S=sys.argv[1];c=np.load(S+"/cab_bw.npy").reshape(32,32);w=c==255;miss=c==128
def rects(w,mn=5):
    H=np.concatenate([np.zeros((32,1),int),np.cumsum(w,1)],1);V=np.concatenate([np.zeros((1,32),int),np.cumsum(w,0)],0);o=[]
    for r1 in range(32):
        for r2 in range(r1+mn,32):
            ok=lambda a,b:H[r1,b+1]-H[r1,a]==0 and H[r2,b+1]-H[r2,a]==0
            cs=[k for k in range(32) if V[r2+1,k]-V[r1,k]==0]
            for a,b in itertools.combinations(cs,2):
                if b-a>=mn and ok(a,b): o.append((2*(r2-r1+b-a),r1,r2,a,b))
    return sorted(o,reverse=True)
R=rects(w);print(len(R),R[:25])
rng=np.random.default_rng(0);cells=np.argwhere(~miss);v=w[~miss];mx=[]
for _ in range(200): q=np.zeros((32,32),bool);q[~miss]=rng.permutation(v);r=rects(q);mx.append(r[0][0] if r else 0)
print("random: biggest closed box perimeter mean",np.mean(mx),"max",max(mx))
def runs(w,ax):
    o=[]
    for i in range(32):
        l=w[i] if ax==0 else w[:,i];s=None
        for j in range(33):
            if j<32 and not l[j]: s=j if s is None else s
            elif s is not None:
                if j-s>=9:o.append(("row" if ax==0 else "col",i,s,j-1))
                s=None
    return o
print(runs(w,0));print(runs(w,1))
L=np.zeros((32,32),bool)
for k,i,a,b in runs(w,0)+runs(w,1):
    if k=="row":L[i,a:b+1]=1
    else:L[a:b+1,i]=1
m=~miss&~L;print("cells in long lines",L.sum(),"elsewhere black share",(~w&m).sum()/m.sum(),m.sum())
x=~w; 
for nm,h in(("mirror",x[:,::-1]),("flip",x[::-1]),("rot180",x[::-1,::-1]),("transpose",x.T),("anti",x[::-1,::-1].T)):
    h2={"mirror":miss[:,::-1],"flip":miss[::-1],"rot180":miss[::-1,::-1],"transpose":miss.T,"anti":miss[::-1,::-1].T}[nm];k=~miss&~h2;print(nm,round((x[k]==h[k]).mean(),3),end="; ")
p=(~w&~miss).sum()/(~miss).sum();print("chance",round(p*p+(1-p)**2,3))
# formulas
rr,cc=np.mgrid[:32,:32];k=~miss;y=x[k];best=[]
F={}
for a in range(32):
  for b in range(32):
    F[f"{a}r+{b}c"]=(a*rr+b*cc);F[f"{a}r^{b}c"]=(a*rr)^(b*cc);F[f"{a}r&{b}c"]=(a*rr)&(b*cc);F[f"{a}r|{b}c"]=(a*rr)|(b*cc);F[f"(r+{a})(c+{b})"]=(rr+a)*(cc+b);F[f"(r+{a})^(c+{b})"]=(rr+a)^(cc+b);F[f"(r-{a})2+(c-{b})2"]=(rr-a)**2+(cc-b)**2
    F[f"max(|r-{a}|,|c-{b}|)"]=np.maximum(abs(rr-a),abs(cc-b))
fk=[];X=[]
for n,f in F.items():
    f=f[k]
    for t in range(8): X.append((f>>t)&1);fk.append(f"bit{t} {n}")
    for md in(3,5,7): 
        for q in range(md): X.append(f%md==q);fk.append(f"{n} mod{md}=={q}")
X=np.array(X,dtype=np.float32);X-=X.mean(1,keepdims=True);sd=np.sqrt((X**2).sum(1));g=sd>3;X=X[g]/sd[g,None];fk=[a for a,b in zip(fk,g) if b]
def sc(y): y=y-y.mean();return np.abs(X@(y/np.sqrt(y@y)))
s=sc(y.astype(np.float32));o=np.argsort(-s)[:6];print(len(fk),"formulas; best corr",[(fk[i],round(float(s[i]),3)) for i in o])
sh=[sc(rng.permutation(y).astype(np.float32)).max() for _ in range(60)];print("shuffled best mean",np.mean(sh),"max",max(sh))
