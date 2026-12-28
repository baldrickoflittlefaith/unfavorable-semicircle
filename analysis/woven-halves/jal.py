"JALVINSACH: which rows do the cube's edges come from, and do the points come in order?   nice python -B analysis/woven-halves/jal.py PICS.npz"
import numpy as np, sys
from scipy.stats import spearmanr
R=np.random.default_rng(1); J=np.load(sys.argv[1])["JALVINSACH"][4:].astype(int); H,W,_=J.shape; row=np.repeat(np.arange(H),W); col=np.tile(np.arange(W),H); P=J.reshape(-1,3); lit=P.max(1)>40
N=("corner","edge","diagonal","face","inside")
def kind(p,t):
    e=((p<=t)|(p>=255-t)).sum(1); d=p.max(1)-p.min(1)<=t
    return np.select([e==3,e==2,d,e==1],[0,1,2,3],4)
share=lambda k:np.bincount(k,minlength=5)/len(k)
for t in (12,6,24):
    print("\n== near an end: within",t); k=np.full(len(P),-1); k[lit]=kind(P[lit],t)
    for h,n in enumerate(("even","odd")):
        s=lit&(row%2==h); q=P[s]; S=[]
        for _ in range(1000 if t==12 else 200):
            z=np.stack([R.permutation(q[:,i]) for i in range(3)],1); z=z[z.max(1)>40]; S.append(share(kind(z,t)))
        S=np.array(S); print("%s rows, %d lit:"%(n,s.sum())," | ".join("%s %.3f (luck %.3f, %.3f-%.3f)"%(N[i],share(k[s])[i],S[:,i].mean(),S[:,i].min(),S[:,i].max()) for i in range(5)))
    for i in (0,1,2,3,4):
        c=np.bincount(row[k==i],minlength=H); e,o=c[0::2],c[1::2]; f=e.sum()/c.sum(); L=[]
        for _ in range(1000): w=R.random(len(e))<.5; L.append(np.where(w,e,o).sum()/c.sum())
        print("   %s: %d in all, on even rows %.3f (luck %.3f-%.3f)"%(N[i],c.sum(),f,min(L),max(L)))
    if t!=12: continue
    K=k
print("\n== order, within 12. edge: free channel, the ends of the other two | half, points | rank correlation with order, row, column | step / shuffled step (share of 1000 shuffles as small)")
E=[(f,a,b) for f in range(3) for a in (0,1) for b in (0,1)]+[None]; good=0; tot=0
for e in E:
    if e is None: m=K==2; v=P.mean(1); n="diagonal"
    else:
        f,a,b=e; g=[i for i in range(3) if i!=f]; near=lambda c,x:(P[:,c]>=243) if x else (P[:,c]<=12); m=(K==1)&near(g[0],a)&near(g[1],b); v=P[:,f]; n="%s, %s=%d %s=%d"%("RGB"[f],"RGB"[g[0]],a*255,"RGB"[g[1]],b*255)
    for h,hn in enumerate(("even","odd")):
        i=np.where(m&(row%2==h))[0]
        if len(i)<30: print("%-22s %-4s %5d  too few"%(n,hn,len(i))); continue
        x=v[i]; r=[spearmanr(x,y)[0] for y in (i,row[i],col[i])]; st=np.abs(np.diff(x)).mean(); S=[np.abs(np.diff(R.permutation(x))).mean() for _ in range(1000)]
        ok=max(map(abs,r))>=.5 or st<.5*np.mean(S); good+=ok; tot+=1
        print("%-22s %-4s %5d  %+.2f %+.2f %+.2f  %.2f (%.3f) %s  value quartiles %s"%(n,hn,len(i),*r,st/np.mean(S),np.mean(np.array(S)<=st),"IN ORDER" if ok else "",np.percentile(x,[25,50,75]).astype(int).tolist()))
print("in order:",good,"of",tot)
