"""python3 -B ten.py LATE.npz : exactly ten? Later part of the series only (after BRILL 21001). Real counts against ten, nine or eleven random dots worked out without any coder, hidden if within 10 to 13 levels of the
background or on the same place. Added at the end."""
import sys,numpy as np; from dots import *
Y=load(sys.argv[1])[0]; v,q,d,b=find(Y); n=np.bincount(v,minlength=len(Y)); g=np.random.default_rng(2)
def show(t,n,k): h=np.bincount(np.minimum(n[k],12),minlength=13)/k.sum()*100; print(f'  {t:28s} mean {n[k].mean():.3f}  4 to 12, %:',' '.join('%.1f'%x for x in h[4:]))
for lo,hi in ((0,30),(30,45),(55,65),(65,90),(0,256)):
    k=(b>=lo)&(b<hi); print(f'background {lo} to {hi}: {k.sum()} videos'); show('real',n,k)
    for N in (9,10,11):
        for t in ((10,13) if N==10 else (10,)):
            y=16+g.integers(0,256,(len(Y),N,3))@[.299,.587,.114]*219/255; p=np.sort(np.where(abs(y-b[:,None])>t,g.integers(0,2500,y.shape),-np.arange(1,N+1)),1); m=((np.diff(p,axis=1)!=0)&(p[:,1:]>=0)).sum(1)+(p[:,0]>=0); show(f'{N} random dots, hidden {t}',m,k)
print('videos with 11 or more:',np.flatnonzero(n>10)); 
for i in np.flatnonzero(n>10): print([(int(a//50),int(a%50),round(float(x),1)) for a,x in zip(q[v==i],d[v==i])])
