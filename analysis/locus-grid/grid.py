"""Look for a regular grid in LOCUS's points with a 3D Fourier transform. Run from the project folder. Usage: grid.py peaks"""
import numpy as np, os, sys
D="analysis/ramps/data/locus-%d.s2.rgb"
def copy(k): return np.concatenate([np.fromfile(D%i,np.uint8).reshape(-1,3) for i in (2*k,2*k+1)])
def distinct(a): return np.unique(a[a.min(1)>20],axis=0).astype(float)
def spec(P):
    q=np.floor(P+.5).astype(int); q=q[((q>=0)&(q<256)).all(1)]; H=np.bincount(np.ravel_multi_index(q.T,(256,)*3),minlength=256**3).reshape((256,)*3).astype(np.float32)
    return (np.abs(np.fft.rfftn(H))**2/len(q)).astype(np.float32)
f=np.fft.fftfreq(256); FX,FY,FZ=np.meshgrid(f,f,np.arange(129)/256,indexing="ij",sparse=True); R=np.sqrt(FX**2+FY**2+FZ**2)
def exact(P,k):
    k=np.atleast_2d(k); return np.array([abs(np.exp(-2j*np.pi*(P@v)).sum())**2/len(P) for v in k])
def refine(P,k,step=.001):
    """climb to the exact top near k"""
    k0=np.array(k,float); k=k0; b=exact(P,k)[0]
    while step>2e-5:
        c=k+step*np.array([[i,j,l] for i in(-1,0,1) for j in(-1,0,1) for l in(-1,0,1)]); s=exact(P,c); i=s.argmax()
        if s[i]>b and np.linalg.norm(c[i]-k0)<.006: k,b=c[i],s[i]
        else: step/=2
    return k,b
def shell(S,r): return S[(R>r*.9)&(R<r*1.1)]
def flat(S):
    """strength divided by the median at the same repeat length"""
    b=(R*200).astype(int); m=np.array([np.median(S[b==i]) if i<=80 else 1 for i in range(b.max()+1)]); return S/np.interp(R*200-.5,np.arange(len(m)),m)
def peaks(S,n=25,lo=1/40,hi=1/3,sep=.012):
    T=np.where((R>lo)&(R<hi),S,0).ravel(); o=np.argpartition(-T,20000)[:20000]; o=o[np.argsort(-T[o])]; out=[]
    for i in o:
        a,b,c=np.unravel_index(i,S.shape); v=np.array([f[a],f[b],c/256])
        if all(min(np.linalg.norm(v-u),np.linalg.norm(v+u))>sep for u,_ in out): out.append((v,T[i]))
        if len(out)==n: break
    return out
if __name__=="__main__":
    for k in range(8):
        a=copy(k); P=distinct(a); S=spec(P); C=flat(S); print("COPY",k,"frames",len(a),"different colours",len(P),flush=True)
        for v,c in peaks(C,20 if k==0 else 10):
            v,s=refine(P,v); r=np.linalg.norm(v); print("  repeat %.2f levels  direction %s  k %s  strength %.0f  contrast %.0f"%(1/r,(v/r).round(3),v.round(4),s,c),flush=True)
