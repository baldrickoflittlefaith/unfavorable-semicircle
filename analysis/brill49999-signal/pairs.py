from sym import *
import est, itertools
a=np.memmap(S+"a.f32","<f4").reshape(-1,2)[:,1]; f=int(np.load(S+"first.npy"))-5.25; N=int(151*sr)
cp={"copies joined":np.load(S+"src.npy").astype(float),"forward copy alone":np.array(a[:N],float)}
i=np.floor(1191.28791*sr)-np.arange(N); cp["backward copy alone"]=np.array(a[np.clip(i.astype(int),0,len(a)-1)],float)
rng=np.random.default_rng(3)
def R(u,p,q):
    d=np.exp(2j*np.pi*(u[1:,q]-u[:-1,q])/256); e=np.exp(-2j*np.pi*u[:-1,p]/256); r=abs((d*e).mean()); c=[abs((d*rng.permutation(e)).mean()) for _ in range(60)]; return (r-np.mean(c))/(np.std(c)+1e-3)
for nm,x in cp.items():
    est.x=x; w,s=fit(f,280,160); v=read(w,f,200,200)
    var=[c for c in range(68) if v[:,c].std()>30]; o=sorted(((R(v,p,q),p,q) for p in range(68) for q in range(68) if p!=q and v[:,q].std()>20 and v[:,p].std()>20),reverse=True)
    print(nm,"rms %.1f"%s,"varying places",var,"best pairs",[(round(float(r),3),p,q) for r,p,q in o[:5]],"(24,28) rank",[k for k,(r,p,q) in enumerate(o) if (p,q)==(24,28)][0]+1,"of",len(o))
    n=f+68*200+np.arange(200*68); y=np.concatenate([np.c_[sfeat(n[k:k+4000]),np.ones(len(n[k:k+4000]))]@w for k in range(0,len(n),4000)])
    for W_ in (67,69): z=y[:len(y)//W_*W_].reshape(-1,W_); q=sorted(((R(z,p,q),p,q) for p in range(W_) for q in range(W_) if p!=q and z[:,q].std()>20 and z[:,p].std()>20),reverse=True); print("   width",W_,"best",round(float(q[0][0]),3),q[0][1:])
    z=v[::-1]; o=sorted(((R(z,p,q),p,q) for p in range(68) for q in range(68) if p!=q and v[:,q].std()>20 and v[:,p].std()>20),reverse=True); print("   rows backwards: best",round(float(o[0][0]),1),o[0][1:],"(24,28):",round(float([r for r,p,q in o if (p,q)==(24,28)][0]),1))
