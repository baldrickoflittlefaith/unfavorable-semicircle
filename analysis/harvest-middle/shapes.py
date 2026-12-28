"""The four-pointed shapes as the wrapped values of a 200 Hz tone: fitted on one tile at 5:45, predicted on three others. Run in WORK."""
import numpy as np; from scipy.optimize import differential_evolution
from points import *
V=((vals(20700,300)/128+128)-5.5)/.96; V=V[:len(V)//8*8].reshape(-1,8); lv=np.clip(V[:,3:6].mean(1),0,255); np.save("lv20700.npy",lv)
W=220.5
def tile(r0,h):   # rows r0-h..r0+h
    i=np.arange(int((r0-h)*W),int((r0+h)*W)); return i,lv[i]
def model(i,p,r0,w=110.25):   # p: u0,a,b,c ; row counted from r0
    u=(i-p[0])%W; d=(i-p[0])/W-r0; f=np.where(u<w,np.sin(np.pi*u/w),0); return (p[1]+p[2]*d**2*1e-3+p[3]*d**4*1e-6)*f,u<w
def score(i,y,p,r0,bins=16,T=None,**k):
    s,m=model(i,p,r0,**k); m&=((i-p[0])%W>4)&((i-p[0])%W<106); q=(s[m]%1*bins).astype(int); z=y[m]
    if T is None: n=np.bincount(q,minlength=bins); T=np.bincount(q,z,bins)/np.maximum(n,1)
    return np.corrcoef(T[q],z)[0,1],T
if __name__=="__main__":
    r0=138.5; i,y=tile(r0,30)
    f=lambda p:-score(i,y,p[:4],p[4])[0]
    R=differential_evolution(f,[(32,36),(4,12),(0,12),(-6,6),(135,142)],popsize=40,maxiter=150,seed=1,tol=1e-6); p=R.x; r,T=score(i,y,p[:4],p[4]); print("fitted tile r %.3f"%r,np.round(p,3)); print("fold",T.astype(int)); np.save("p2.npy",p); np.save("T2.npy",T)
    # chance level: same search, tile run backwards inside each row pair is symmetric, so rows shuffled
    rng=np.random.default_rng(0); yy=y.copy().reshape(-1); yy=np.roll(yy.reshape(2,-1),1,0).ravel() if len(yy)%2==0 else yy[::-1]
    R2=differential_evolution(lambda p:-score(i,yy,p[:4],p[4])[0],[(32,36),(4,12),(0,12),(-6,6),(135,142)],popsize=20,maxiter=60,seed=1); print("same search, halves swapped: %.3f"%-R2.fun)
    for k in (200,400,600):
        j=np.arange(int((p[4]+k-30)*W),int((p[4]+k+30)*W)); z=lv[j]; print("tile +%d rows"%k,"predicted r %.3f"%score(j,z,p[:4],p[4]+k,T=T)[0],"moved 7 rows %.3f"%score(j,z,p[:4],p[4]+k+7,T=T)[0], "against tile itself %.3f"%np.corrcoef(lv[j],lv[(j-int(k*W))])[0,1])
    p=np.load('p2.npy'); T=np.load('T2.npy'); w=[]
    for k in (200,400,600):
        j=np.arange(int((p[4]+k-30)*W),int((p[4]+k+30)*W)); z=lv[j]; s,m=model(j,p[:4],p[4]+k); m&=((j-p[0])%W>4)&((j-p[0])%W<106); y=z[m]; sm=s[m]
        print("tile +%d: wrapped %.3f | the tone itself, held or joined, no wrapping %.3f | its square %.3f | cosine of it %.3f"%(k,np.corrcoef(T[(sm%1*16).astype(int)],y)[0,1],np.corrcoef(sm,y)[0,1],np.corrcoef(sm**2,y)[0,1],np.hypot(np.corrcoef(np.cos(2*np.pi*sm),y)[0,1],np.corrcoef(np.sin(2*np.pi*sm),y)[0,1])))
    
    r=np.load('read.npy'); o=20700*625
    for k in (0,200,400,600):
        j=np.arange(int((p[4]+k-30)*W),int((p[4]+k+30)*W)); s,m=model(j,p[:4],p[4]+k); fr=T[(s%1*16).astype(int)]; y=r[o+j].astype(float); g=m&((j-p[0])%W>4)&((j-p[0])%W<106); full=np.sin(2*np.pi*(j-p[0])/W)
        a=np.c_[s[g],fr[g],np.ones(g.sum())]; print("tile +%d: read values against the tone (bright half) %.3f, against the fringes %.3f; whole rows against a 200 Hz sine %.3f"%(k,np.corrcoef(y[g],s[g])[0,1],np.corrcoef(y[g],fr[g])[0,1],np.corrcoef(y,full)[0,1]))
