import sys; o=sys.argv[1]
import numpy as np
F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); z=np.load(o+"/colour.npz"); cor,V=z["cor"],z["V"]; P=14130; T=342.48; nv=len(V)
f=np.arange(2,len(F)); f=f[cl[f]==0]; key=((f-2)//P)*nv+cor[(f-2)%P]; ph=(f%T)/T*48; b=(f//T).astype(int)*3+np.clip(((ph-1)/17*3).astype(int),0,2); x=F[f].copy(); ok=np.ones(len(f),bool)
def mean(k,y,w,n): c=np.bincount(k,w,n); return np.stack([np.bincount(k,y[:,i]*w,n) for i in range(3)],1)/np.maximum(c,1e-9)[:,None],c
d=np.zeros((b.max()+1,3)); w=np.ones(len(f))
for it in range(60):
    y,c=mean(key,x-d[b],w,7*nv); r=x-d[b]-y[key]; m=(c[key]>1.5); e,cc=mean(b,(x-y[key])*1.0,w*m,len(d)); 
    d=np.where(cc[:,None]>5,e,d); d-=d.mean(0); s=np.linalg.norm(x-d[b]-y[key],axis=1); w=1/(1+(s/3)**2)
y,c=mean(key,x-d[b],w,7*nv); print("spread of the offsets R G B",d.std(0).round(2)); X=F.copy(); X[f]=x-d[b]
D=[];rng=np.random.default_rng(0); q=np.argsort(key,kind="stable"); a,bb=q[:-1],q[1:]; m=key[a]==key[bb]; 
for nm,Y in (("before",F),("after",X)): e=np.linalg.norm(Y[f[a[m]]]-Y[f[bb[m]]],axis=1); g=abs(f[a[m]]-f[bb[m]]); print(nm,"two uses, median distance: gap under 50:",np.median(e[g<50]).round(2),"over 200:",np.median(e[g>200]).round(2))
np.save(o+"/steady.npy",X)
rs=np.array([[np.corrcoef(d[:-1,i],d[1:,i])[0,1] for i in range(3)]]).round(2); print("offset of one third with the next",rs.tolist()); print("R:G:B offsets correlate",np.corrcoef(d.T).round(2).tolist())
