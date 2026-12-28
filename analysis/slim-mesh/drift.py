import sys; o=sys.argv[1]
import numpy as np
z=np.load(o+"/colour.npz"); C,N,V,cor=z["C"],z["N"],z["V"].astype(float),z["cor"]; F=np.load(o+"/rgb.npy"); cl=np.load(o+"/cl.npy"); P=14130; rng=np.random.default_rng(0)
W=np.zeros((6,len(V))); n=np.arange(P)
for k in range(6):
    f=n+2+k*P; q=(f<len(F))&(cl[np.minimum(f,len(F)-1)]==0); s=np.bincount(cor[q],f[q],len(V)); W[k]=s/np.maximum(np.bincount(cor[q],minlength=len(V)),1)
def cca(a,b):
    a=a-a.mean(0);b=b-b.mean(0); q1=np.linalg.qr(a)[0];q2=np.linalg.qr(b)[0]; return np.linalg.svd(q1.T@q2)[1][0]
m=N[:5]>0; t=W[:5][m]; x=C[:5][m]; x=x-x.mean(0); T=5*P; fs=np.arange(.25,60,.25); print(len(t),"values")
def spec(x): return np.array([[abs((x[:,c]*np.exp(-2j*np.pi*f*t/T)).sum())**2/len(t)/x[:,c].var() for c in range(3)] for f in fs])
s=spec(x); sh=np.array([spec(x[rng.permutation(len(x))]).max(0) for _ in range(20)]); print("shuffled highest",sh.max(0).round(1))
for c in range(3): i=np.argsort(-s[:,c])[:8]; print("RGB"[c],"cycles over five rounds, power, size in levels:",[(float(fs[j]),round(float(s[j,c]),1),round(float(2*np.sqrt(s[j,c]/len(t))*x[:,c].std()),1)) for j in i])
b=(t/T*40).astype(int); print("mean colour in 40 equal stretches of time (error about",(x.std(0)/np.sqrt(len(t)/40)).round(1),")"); print([(x[b==i].mean(0)).round(1).tolist() for i in range(40)])
f=np.arange(1,31)/1.0; A=np.concatenate([np.c_[np.cos(2*np.pi*g*t/T),np.sin(2*np.pi*g*t/T)] for g in f],1); y=x-A@np.linalg.lstsq(A,x,rcond=None)[0]; k=np.where(m)[0]; v=np.where(m)[1]
for r in range(5): q=k==r; print("round",r+1,"place dependence before",round(cca(V[v[q]],x[q]),3),"after",round(cca(V[v[q]],y[q]),3),"chance",round(max(cca(V[v[q]],y[q][rng.permutation(q.sum())]) for _ in range(100)),3))
