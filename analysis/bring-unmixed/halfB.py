"""Half B, opened once: marks B1 to B5 and step 4   -> halfB.txt"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from method import *; from undoA import less
P=lay(np.clip(rgb(),0,255)); O,p=orbits(P); H=halves(len(O)); a=all4(O[~H]); X,C=a[:,0],a[:,1]; f=lambda c,x=X:(explained(x,c,.81,.41)[1]>=0).sum()
print("B1 names: all",call(a),"R G B",[call(a,i) for i in range(3)]); [print("   ","RGB"[i],"dark on dark, dark on bright, bright on dark, bright on bright:",[(round(q[0],3),q[1],q[2]) for q in rates(a[:,0,i],a[:,1,i])]) for i in range(3)]
mid=((X>30)&(X<225)).any(1).sum(); print("B2 middle steps",mid,"explained: turn 1 %.3f, half %.3f, turn 3 %.3f"%tuple(f(a[:,t])/mid for t in (1,2,3)))
S=step(O)
def tab(sel): s=all4(S[sel]); T=np.zeros((6,6)); np.add.at(T,(s[:,0].ravel(),s[:,1].ravel()),1); return T
def chi(h): a,b=tab(h),tab(~h); k=a+b>=20; e=(a+b)*a.sum()/(a+b).sum(); g=a+b-e; return (((a-e)**2/np.maximum(e,1e-9)+(b-g)**2/np.maximum(g,1e-9))[k]).sum()
rng=np.random.default_rng(5); q=[]
for _ in range(200): h=np.zeros(len(O),bool); h[rng.permutation(len(O))[:H.sum()]]=1; q.append(chi(h))
print("B3 chi-square A against B %.1f, 95%% of 200 random halvings below %.1f"%(chi(H),np.quantile(q,.95)))
n=147; yy,xx=np.mgrid[:n,:n]; use=np.zeros((n,n),bool)
for j in range(4): use[np.rot90(yy,j)[p[~H][:,0]+73,p[~H][:,1]+73],np.rot90(xx,j)[p[~H][:,0]+73,p[~H][:,1]+73]]=1
R=np.rot90(P); r=[]; mv=[(y,x) for y in range(-3,4) for x in range(-3,4) if (y+x)%2==0]
for d in mv: c=np.roll(R,d,(0,1))[use]; k=np.isfinite(c[:,0]); r.append((round(f(c[k],P[use][k])/((P[use][k]>30)&(P[use][k]<225)).any(1).sum(),3),d))
print("B4 explained at (0, 0)",dict((d,v) for v,d in r)[(0,0)],"highest others",sorted(r)[::-1][1:4],len(mv)-1,"moves")
b=less(P.max(2)); rb=np.rot90(b); own=[];
def like(u,v): k=np.isfinite(u)&np.isfinite(v); return np.corrcoef(u[k],v[k])[0,1]
l0=like(b,rb); w=[(round(like(b,np.roll(rb,d,(0,1)))-l0*like(b,np.roll(b,d,(0,1))),3),d) for d in mv if d!=(0,0)]; print("step 4 (whole picture): likeness at (0,0) %.3f, highest above the expectation"%l0,sorted(w)[::-1][:3])
_,j=explained(P[use],R[use],.81,.41); Q=np.full_like(P,np.nan); Q[use]=np.where((j>=0)[:,None],COR[j],P[use]); W=np.where(use[...,None],P,np.nan)
for i in range(3):
    z=less(Q[...,i]); o=less(W[...,i]); print("B5","RGB"[i],"before: turn 1 %.3f half %.3f | copy taken away: turn 1 %.3f half %.3f"%(like(o,np.rot90(o)),like(o,np.rot90(o,2)),like(z,np.rot90(o)),like(z,np.rot90(o,2))))
