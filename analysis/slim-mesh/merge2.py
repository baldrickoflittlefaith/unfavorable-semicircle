"""Test 2c. PYTHON -B merge2.py SCRATCH"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
RGB=np.load(o+"/rgb.npy"); T=342.48; n=np.arange(len(RGB)); b=((n%T)/T*48).astype(int); cl=np.where(b<=17,0,np.where((b>=21)&(b<=44),1,2))
Y=np.load(o+"/yuv.npy"); L=np.array([Y[b==i,0].mean() for i in range(48)]); RGB=RGB-1.164*(np.interp((n%T)/T*48-.5,np.arange(-1,49),np.r_[L[-1],L,L[0]])-L.mean())[:,None]   # brightness by phase taken off
np.save(o+"/flat.npy",RGB); np.save(o+"/cl.npy",cl); X=rounds(RGB).astype("f4"); K=rounds(cl[:,None])[:,:,0]
print("clean rounds per place",np.bincount((K==0).sum(0),minlength=7))
ed=np.r_[0,.5,1,1.5,2,3,4,5,6,8,10,12,14,16,18,20,22,24,26,30,35,40,50,300]; nb=len(ed)-1; rng=np.random.default_rng(1)
cc=lambda i,j:np.array([[0,1,3],[1,2,4],[3,4,5]])[i,j]; names=["clean-clean","clean-disturbed","disturbed-disturbed","clean-ramp","disturbed-ramp","ramp-ramp"]
den=lambda d,w=.5:(lambda h:h/h.sum())(np.histogram(d,ed)[0]+w)
a,b=rng.integers(0,P,(2,1000000)); f0=np.stack([den(np.linalg.norm(X[k,a]-X[k,b],axis=1)) for k in range(6)])
p=np.load(o+"/pairs.npy") if len(sys.argv)<3 else np.load(o+"/pairs2.npy"); a,b,s=p[:,0].astype(int),p[:,1].astype(int),p[:,2]; q=np.linalg.norm(X[:,a]-X[:,b],axis=2); cp=cc(K[:,a],K[:,b])
def table(LL):
    tot=np.stack([LL[k,cp[k],np.clip(np.searchsorted(ed,q[k],side="right")-1,0,nb-1)] for k in range(6)]); r=tot.sum(0)-tot; f=[]
    for c in range(6): d=np.concatenate([q[k][(r[k]>9)&(cp[k]==c)&(b-a>12)] for k in range(6)]); f.append(den(d))
    return np.stack(f)
f1=np.repeat(den(q[:,(s>13)&(b-a>12)].ravel())[None],6,0)
for it in range(4): LL=np.log(f1[None]/f0[:,None]).astype("f4"); f1=table(LL)
for c in range(6): print(names[c],"share within 3, 5, 8, 14, 24:",[round(float(f1[c][ed[1:]<=z].sum()),3) for z in (3,5,8,14,24)])
LL=np.log(f1[None]/f0[:,None]).astype("f4"); np.savez(o+"/score2.npz",ed=ed,LL=LL)
def full(X,K,keep):
    H=np.arange(-80,60.); h=np.zeros(len(H)-1,int); out=np.zeros((P,P),"f2") if keep else None
    for i in range(0,P,300):
        r=np.arange(i,min(P,i+300)); s=0
        for k in range(6): d=np.sqrt(((X[k,r][:,None]-X[k][None])**2).sum(2)); s=s+LL[k][cc(K[k,r][:,None],K[k][None]),np.clip(np.searchsorted(ed,d,side="right")-1,0,nb-1)]
        if keep: out[r]=s
        s[r[:,None]>=np.arange(P)[None]]=-99; h+=np.histogram(s,H)[0]
    return h,out
H=np.arange(-80,60.); ht,S=full(X,K,1); np.save(o+"/S.npy",S); i,j=np.where(np.triu(S,1)>4); np.save(o+"/pairs2.npy",np.c_[i,j,S[i,j].astype("f8")])
hc,_=full(np.stack([np.roll(X[k],1000*k,0) for k in range(6)]),np.stack([np.roll(K[k],1000*k) for k in range(6)]),0)
for z in range(0,26,2): m=int(z+80); print("score >",z,"true",ht[m:].sum(),"misaligned",hc[m:].sum())
