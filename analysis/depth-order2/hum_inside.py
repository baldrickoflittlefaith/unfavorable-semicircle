# how much can the gap be bridged? Gaussian test at inner cuts, by state
import numpy as np
from scipy.signal import resample_poly
z=np.load("sides.npz");M=((z["L"].astype(float)+z["R"])/2);R=44100;n=99328;D=16;r=R/D
rng=np.random.default_rng(0)
def lowp(x,hi):
    F=np.fft.rfft(x,1<<17);f=np.fft.rfftfreq(1<<17,1/R);return np.fft.irfft(F/(1+(f/hi)**12),1<<17)[...,:x.shape[-1]]
w=np.sin(np.pi/2*(np.arange(1024)+.5)/1024)
def cutA(x,p,k):   # last k decimated samples of a clip that ends at p, faded as the coder does
    s=x[p-k*D-1024:p].copy();t=s[-1024:];s[-1024:]=w[::-1]*(w[::-1]*t+w*t[::-1]);return s
def cutB(x,p,k):
    s=x[p:p+k*D+1024].copy();t=s[:1024];s[:1024]=w*(w*t-w[::-1]*t[::-1]);return s
for hi in(100,200,400):
  X=lowp(M,hi)
  for ln in(.15,.3):
    k=int(ln*R)//D
    def feats(js,reps):
        a=[];b=[];J=[]
        for _ in range(reps):
            for j in js:
                p=rng.integers(k*D+3000,n-k*D-2201-3000);a.append(cutA(X[j],p,k)[::-1][D//2::D][:k]);b.append(cutB(X[j],p+2201,k)[D//2::D][:k]);J.append(j)
        return np.array(a),np.array(b),np.array(J)
    top=[]; 
    perm=rng.permutation(100)
    for f in range(5):
        te=perm[f::5];tr=np.setdiff1d(perm,te);a,b,_=feats(tr,150);sa=np.sqrt((a[:,64:]**2).mean(1));sb=np.sqrt((b[:,64:]**2).mean(1));a=a/sa[:,None];b=b/sb[:,None]
        Z=np.c_[a,b];C=Z.T@Z/len(Z);nug=.003*np.eye(k);Ka=C[:k,:k]+nug;Kb=C[k:,k:]+nug;Cb=C[k:,:k];G=Cb@np.linalg.inv(Ka);Vv=Kb-G@Cb.T;Vi=np.linalg.inv(Vv);Kbi=np.linalg.inv(Kb)
        cc=np.linalg.svd(np.linalg.inv(np.linalg.cholesky(Kb))@Cb@np.linalg.inv(np.linalg.cholesky(Ka)).T)[1]
        for rep in range(20):
            a,b,J=feats(range(100),1);a/=np.sqrt((a[:,64:]**2).mean(1))[:,None];b/=np.sqrt((b[:,64:]**2).mean(1))[:,None];P=a@G.T
            S=-.5*(np.einsum("ij,jk,ik->i",P,Vi,P)[:,None]-2*P@Vi@b.T+np.einsum("ij,jk,ik->i",b,Vi-Kbi,b)[None])
            for j in te:top.append((S[j]>S[j,j]).sum()+1)
    top=np.array(top);print(f"low-pass {hi} Hz, {ln} s each side: first {100*(top==1).mean():.1f}%, top5 {100*(top<=5).mean():.1f}%, mean log rank {np.log(top).mean():.2f} | canonical correlations",np.round(cc[:8],2),"info bits %.1f"%(-.5*np.log2(1-np.minimum(cc,.999)**2).sum()),flush=True)
