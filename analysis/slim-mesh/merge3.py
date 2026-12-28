"""Test 2d, on the graphics card.  python3 -B analysis/slim-mesh/merge3.py SCRATCH"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
import torch,numpy as np
from common import *
from scipy.ndimage import gaussian_filter
RGB=np.maximum(np.load(o+"/rgb.npy"),8); n=np.arange(len(RGB)); b=((n%342.48)/342.48*48).astype(int); c=np.where((b>=1)&(b<=17),0,np.where((b>=21)&(b<=43),1,2)); X=np.log(rounds(RGB)); K=rounds(c[:,None])[:,:,0]
st=.012; G=61; h=G//2; dev="cuda"
def grid(u,sm): i=np.round(u/st).astype(int)+h; k=((i>=0)&(i<G)).all(1); g=np.zeros((G,G,G)); np.add.at(g,tuple(i[k].T),1); g=gaussian_filter(g,sm); return g/len(u)
p=np.load(o+"/pairs2.npy"); p=p[p[:,2]>14]; a,b_=p[:,0].astype(int),p[:,1].astype(int)
u=np.concatenate([(X[k,a]-X[k,b_])[(K[k,a]==0)&(K[k,b_]==0)] for k in range(6)]); near=u[(abs(u)<.1).all(1)]; print("undisturbed uses of one corner:",len(u),"share within 10% in every colour",len(near)/len(u),"spread in %",(near.std(0)*100).round(1),"quantiles of |d| in %",(np.quantile(abs(near),[.5,.8,.95],axis=0)*100).round(1).tolist())
cc=grid(np.r_[near,-near],1.0); z=np.load(o+"/off2.npz"); t=np.log1p(z["R"]/z["meta"][:,2:]); T=grid(t,1.2); f=np.fft.rfftn(T,(128,)*3); dd=np.fft.irfftn(f*np.conj(f),(128,)*3); dd=np.roll(dd,(h,h,h),(0,1,2))[:G,:G,:G]; Tm=T[::-1,::-1,::-1]
cr=.5*cc+.5*T; rc=.5*cc+.5*Tm; dr=.5*Tm+.5*dd; rd=.5*T+.5*dd; rr=.25*cc+.25*T+.25*Tm+.25*dd
# order [class of x][class of y], y - x
F=np.stack([np.stack([cc,T,cr]),np.stack([Tm,dd,dr]),np.stack([rc,rd,rr])]); F=.97*F/F.sum((2,3,4),keepdims=True)+.03/G**3; LF=torch.tensor(np.log(F),dtype=torch.float32,device=dev)
# density of the cloud, per class, rounds 1-5 together and round 6
E0,GN=np.log(8),300; 
def dens(P_,): i=np.round((P_-E0)/st).astype(int); g=np.zeros((GN,)*3,"f4"); np.add.at(g,tuple(np.clip(i,0,GN-1).T),1); g=gaussian_filter(g,3); return g/len(P_)+1e-9
lp=np.zeros((6,P))
for grp in ([0,1,2,3,4],[5]):
    for q in range(3):
        g=dens(np.concatenate([X[k][K[k]==q] for k in grp]))
        for k in grp: m=K[k]==q; i=np.clip(np.round((X[k][m]-E0)/st).astype(int),0,GN-1); lp[k,m]=np.log(g[tuple(i.T)])
def score(X,K,lp):
    Xt=torch.tensor(X,dtype=torch.float32,device=dev); Kt=torch.tensor(K,device=dev); lt=torch.tensor(lp,dtype=torch.float32,device=dev); S=np.zeros((P,P),"f2")
    for i in range(0,P,500):
        s=0
        for k in range(6):
            d=torch.round((Xt[k][None]-Xt[k,i:i+500][:,None])/st).long()+h; bad=((d<0)|(d>=G)).any(2); d=d.clamp(0,G-1); v=LF[Kt[k,i:i+500][:,None],Kt[k][None],d[...,0],d[...,1],d[...,2]]; v[bad]=float(np.log(.03/G**3)); s=s+v-lt[k][None]
        S[i:i+500]=s.cpu().numpy()
    S=(S+S.T)/2; np.fill_diagonal(S,-50); return S
S=score(X,K,lp); C=score(np.stack([np.roll(X[k],1000*k,0) for k in range(6)]),np.stack([np.roll(K[k],1000*k) for k in range(6)]),np.stack([np.roll(lp[k],1000*k) for k in range(6)]))
np.save(o+"/S.npy",S); iu=np.triu_indices(P,1); H=np.arange(-100,101.); a=np.histogram(S[iu],H)[0]; b=np.histogram(C[iu],H)[0]
for z in range(-10,42,3): print("score >",z,"true",a[z+100:].sum(),"misaligned",b[z+100:].sum())
print("true pairs per score, by 3:",a[90:150].reshape(-1,3).sum(1).tolist())
