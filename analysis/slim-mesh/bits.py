import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
z=np.load(o+"/off2.npz"); R,m=z["R"],z["meta"]; n=(m[:,0]*P+m[:,1]).astype(int); x=m[:,2:]
B=(R<-6).astype(float); print("share lowered, R G B",B.mean(0).round(3)); print("together: counts of (R,G,B)",{f"{i:03b}":int(((B@[4,2,1])==i).sum()) for i in range(8)}); e=[np.prod([B[:,c].mean() if i>>(2-c)&1 else 1-B[:,c].mean() for c in range(3)])*len(B) for i in range(8)]; print("if independent",np.round(e))
for c in range(3):
    lo=B[:,c]==1; q=np.quantile(x[:,c],[0,.2,.4,.6,.8,1]); print("RGB"[c],"value range -> median offset if lowered, if not, share lowered",[(int(q[i]),int(q[i+1]),round(float(np.median(R[lo&(x[:,c]>=q[i])&(x[:,c]<=q[i+1]),c])),1),round(float(np.median(R[~lo&(x[:,c]>=q[i])&(x[:,c]<=q[i+1]),c])),1),round(float(B[(x[:,c]>=q[i])&(x[:,c]<=q[i+1]),c].mean()),2)) for i in range(5)])
N=6*P; rng=np.random.default_rng(0)
def ac(v):
    a=np.zeros(N);w=np.zeros(N);a[n]=v-v.mean();w[n]=1;f=lambda s:np.fft.irfft(abs(np.fft.rfft(s,2**18))**2)[:N-2000]; W=f(w).round(); return f(a)/np.maximum(W,1)/v.var(),W
for c in range(3):
    r,W=ac(R[:,c]); u=r*np.sqrt(np.maximum(W,1)); u[W<20]=0; i=np.argsort(-abs(u[1:]))[:10]+1; print("RGB"[c],"autocorr lags 1-12",r[1:13].round(2),"strongest (lag, corr, units)",[(int(k),round(float(r[k]),2),round(float(u[k]),1)) for k in i])
    def F(T,v): cc=np.bincount(n%T,minlength=T); s=np.bincount(n%T,v-v.mean(),T); k=cc>0; return ((s[k]**2/cc[k]).sum()/k.sum()/v.var()-1)*np.sqrt(k.sum()/2)
    f=np.array([F(T,R[:,c]) for T in range(2,2001)]); g=np.array([F(T,rng.permutation(R[:,c])) for T in range(2,2001)]); i=np.argsort(-f)[:8]; print("   periods",[(int(k)+2,round(float(f[k]),1)) for k in i],"shuffled max",g.max().round(1))
for a,b in ((0,1),(0,2),(1,2)): print("corr of offsets","RGB"[a]+"RGB"[b],np.corrcoef(R[:,a],R[:,b])[0,1].round(3))
print("phase in triangle: share lowered",[[round(float(B[n%3==i,c].mean()),3) for c in range(3)] for i in range(3)])
