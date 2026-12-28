"""Does the sound play rows of 768 bytes? The jumps of the reading place are solved from one side and judged on the other (CHECKS.txt). python -B rows768.py FROM TO [other_h.npy]"""
from lib import *
import sys
T=SR/2773.; GR=435/1.1; NJ=96; M=395
def values(path,a,b):
    h=np.load(path,mmap_mode="r"); n=int((b-a)*2773); s=h[int(a*SR):int(a*SR)+int(n*T)+3]; return np.stack([np.interp(np.arange(n)*T,np.arange(len(s)),s[:,c]) for c in (0,1)])
def grains(v,ph):
    k=int((v.shape[1]-ph)/GR)-1; st=(ph+np.arange(k)*GR).round().astype(int); return v[:,st[:,None]+np.arange(20,M-8)]            # the overlap is left out
def solve(g,row,c,need=False):
    """g: side, grain, value. Places chosen from side c. Returns likeness with the row above on each side, mean of the grains"""
    K,m=g.shape[1:]; Z=int(K*435+NJ+M+9*row+99); can=np.zeros((2,Z)); w=np.zeros(Z); o=8*row; sc=np.full((2,K),np.nan); J=np.zeros(K,int); idx=np.arange(NJ)[:,None]+np.arange(m)
    for k in range(K):
        p=o+435*k; t=0;u=0
        for q,wt in ((1,1.),(2,.5)): t=t+wt*can[:,p-q*row+idx]; u=u+wt*w[p-q*row+idx]
        t=t/np.maximum(u,1); ok=(u>0); n=ok.sum(1)
        r=(t*g[:,k,None]).sum(2)/np.sqrt((t**2).sum(2)*((g[:,k,None]**2)*ok).sum(2)+1e-9); r[:,n<120]=-1
        if n.max()>=120: j=int(r[c].argmax()); sc[:,k]=r[:,j]
        else: j=NJ//2
        J[k]=j; s=p+j; can[:,s:s+m]=g[:,k]; w[s:s+m]=1
    m2=np.nanmean(sc,1); return (m2,J,can[:,o:],w[o:]) if need else m2
if __name__=="__main__":
    a,b=float(sys.argv[1]),float(sys.argv[2]); f=sys.argv[3] if len(sys.argv)>3 else W+"/h.npy"; v=values(f,a,b); rng=np.random.default_rng(5)
    for c in (0,1):
        S=[(solve(grains(v,ph),768,c)[c],ph) for ph in range(0,395,13)]; s,ph=max(S); g=grains(v,ph); m=solve(g,768,c); sh=[]
        for _ in range(20): z=solve(g[:,rng.permutation(g.shape[1])],768,c); sh.append(z[1-c])
        R=np.arange(600,1001); y=np.array([solve(g,int(r),c)[1-c] for r in R]); q=np.argsort(-y)[:6]
        print("%g to %g s, chosen from the %s: phase %d; choosing side %.3f, OTHER SIDE %.3f; shuffled, highest of 20 %.3f; best row lengths on the other side"%(a,b,("left","right")[c],ph,m[c],m[1-c],max(sh)),[(int(R[i]),round(float(y[i]),3)) for i in q],flush=True)
