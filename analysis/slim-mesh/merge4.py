"""Test 2d.  PYTHON -B analysis/slim-mesh/merge4.py SCRATCH"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import numpy as np
from common import *
from scipy.ndimage import gaussian_filter
RGB=np.maximum(np.load(o+"/rgb.npy"),8); n=np.arange(len(RGB)); b=((n%342.48)/342.48*48).astype(int); c=np.where((b>=1)&(b<=17),0,np.where((b>=21)&(b<=43),1,2)); X=np.log(rounds(RGB)); K=rounds(c[:,None])[:,:,0]
st=.012; G=61; h=G//2
def grid(u,sm): i=np.round(u/st).astype(int)+h; k=((i>=0)&(i<G)).all(1); g=np.zeros((G,G,G)); np.add.at(g,tuple(i[k].T),1); g=gaussian_filter(g,sm); return g/len(u)
p=np.load(o+"/pairs2.npy"); p=p[p[:,2]>14]; a,b_=p[:,0].astype(int),p[:,1].astype(int)
u=np.concatenate([(X[k,a]-X[k,b_])[(K[k,a]==0)&(K[k,b_]==0)] for k in range(6)]); near=u[(abs(u)<.1).all(1)]; print("undisturbed uses of one corner:",len(u),"share within 10% in every colour",len(near)/len(u),"spread in %",(near.std(0)*100).round(1),"quantiles of |d| in %",(np.quantile(abs(near),[.5,.8,.95],axis=0)*100).round(1).tolist())
cc=grid(np.r_[near,-near],1.0); z=np.load(o+"/off2.npz"); t=np.log1p(z["R"]/z["meta"][:,2:]); T=grid(t,1.2); f=np.fft.rfftn(T,(128,)*3,axes=(0,1,2)); dd=np.fft.irfftn(f*np.conj(f),(128,)*3,axes=(0,1,2)); dd=np.roll(dd,(h,h,h),(0,1,2))[:G,:G,:G]; Tm=T[::-1,::-1,::-1]
cr=.5*cc+.5*T; rc=.5*cc+.5*Tm; dr=.5*Tm+.5*dd; rd=.5*T+.5*dd; rr=.25*cc+.25*T+.25*Tm+.25*dd
# order [class of x][class of y], y - x
F=np.stack([np.stack([cc,T,cr]),np.stack([Tm,dd,dr]),np.stack([rc,rd,rr])]); F=.97*F/F.sum((2,3,4),keepdims=True)+.03/G**3; LF=np.log(F).astype("f4")
# density of the cloud, per class, rounds 1-5 together and round 6
E0,GN=np.log(8),300; 
def dens(P_,): i=np.round((P_-E0)/st).astype(int); g=np.zeros((GN,)*3,"f4"); np.add.at(g,tuple(np.clip(i,0,GN-1).T),1); g=gaussian_filter(g,3); return g/len(P_)+1e-9
lp=np.zeros((6,P))
for grp in ([0,1,2,3,4],[5]):
    for q in range(3):
        g=dens(np.concatenate([X[k][K[k]==q] for k in grp]))
        for k in grp: m=K[k]==q; i=np.clip(np.round((X[k][m]-E0)/st).astype(int),0,GN-1); lp[k,m]=np.log(g[tuple(i.T)])
def score(X,K,lp):
    S=np.zeros((P,P),"f2"); X=X.astype("f4"); L=LF.reshape(3,3,-1); low=np.float32(np.log(.03/G**3))
    for i in range(0,P,300):
        r=slice(i,min(P,i+300)); s=0
        for k in range(6):
            d=np.rint((X[k][None]-X[k,r][:,None])/st).astype("i4")+h; bad=((d<0)|(d>=G)).any(2); np.clip(d,0,G-1,out=d); v=L[K[k,r][:,None],K[k][None],(d[...,0]*G+d[...,1])*G+d[...,2]]; v[bad]=low; s=s+v-lp[k][None].astype("f4")
        S[r]=s
    for i in range(0,P,1000):
        a=slice(i,i+1000); t=(S[a,i:]+S[i:,a].T)/2; S[a,i:]=t; S[i:,a]=t.T
    np.fill_diagonal(S,-50); return S
def tally(S):
    H=np.arange(-100,101.); h=np.zeros(200,int)
    for i in range(0,P,1000): q=S[i:i+1000].astype("f4"); q[np.arange(i,min(P,i+1000))[:,None]>=np.arange(P)[None]]=-200; h+=np.histogram(q,H)[0]
    return h
S=score(X,K,lp); np.save(o+"/S.npy",S); a=tally(S); del S
b=tally(score(np.stack([np.roll(X[k],1000*k,0) for k in range(6)]),np.stack([np.roll(K[k],1000*k) for k in range(6)]),np.stack([np.roll(lp[k],1000*k) for k in range(6)])))
for z in range(-10,42,3): print("score >",z,"true",a[z+100:].sum(),"misaligned",b[z+100:].sum())
print("true pairs per score, by 3:",a[90:150].reshape(-1,3).sum(1).tolist())
