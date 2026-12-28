#!/usr/bin/env python3
"""LEE: the same line on both sides of a colour/grey border. python3 -I 11_lee_stripes.py LEE_RGB.npz [GALLERY.npz]
Smooth stretches only: a vertical stripe above (grey) and below (red) row 17, and the two horizontal lines in rows 120 and 122. With GALLERY: which pictures have greys piled at 128."""
import sys,itertools,numpy as np
z=np.load(sys.argv[1]);A=np.full((128*128,3),np.nan);A[z["n"]]=z["rgb"];A=A.reshape(128,128,3)
F={"lightness":lambda c:(c.max(-1)+c.min(-1))/2,"average":lambda c:c.mean(-1),"luma 601":lambda c:c@[.299,.587,.114],"luma 709":lambda c:c@[.2126,.7152,.0722]}
C=[];G=[];W=[]
def smooth(v): v=v[~np.isnan(v[:,0])];return len(v)>=3 and np.abs(v-np.median(v,0)).max(1).astype(float).__le__(14).mean()>=.6
def take(v): v=v[~np.isnan(v[:,0])];return np.median(v,0)
for x in range(128):
    a=A[6:13,x]
    if not smooth(a) or np.ptp(take(a))>5: continue
    for lo,hi in((19,24),(24,31),(31,38)):
        b=A[lo:hi,x]
        if smooth(b) and take(b)[0]>245 and np.ptp(take(b))>30 and abs(take(b)[1]-take(b)[2])<8: C.append(take(b));G.append(take(a).mean());W.append(("col",x,lo));break
for y in(120,122):
    L=A[y];g=[i for i in range(128) if not np.isnan(L[i,0]) and np.ptp(L[i])<=6 and L[i].mean()<248];r=[i for i in range(128) if not np.isnan(L[i,0]) and L[i,0]>245 and np.ptp(L[i])>30 and abs(L[i,1]-L[i,2])<8]
    for i in r:
        j=[k for k in g if abs(k-i)<=5]
        if j: C.append(L[i]);G.append(np.median(L[j].mean(1)));W.append(("row",y,i))
C,G=np.array(C),np.array(G);print(len(G),"places",sum(w[0]=="col" for w in W),"stripes",sum(w[0]=="row" for w in W),"line cells")
for w,c,g in list(zip(W,C,G))[:14]: print(w,c.round().tolist(),"grey side",round(float(g)))
rng=np.random.default_rng(0)
for k,f in F.items():
    d=f(C)-G;q=[np.median(np.abs(f(C)-rng.permutation(G))) for _ in range(2000)];print(f"{k:10s} median |error| {np.median(np.abs(d)):.1f}, median signed {np.median(d):+.1f}, correlation {np.corrcoef(f(C),G)[0,1]:.2f}; places shuffled: {np.mean(q):.1f}, min {min(q):.1f}")
if len(sys.argv)>2:
    g=np.load(sys.argv[2])
    for k in g.files:
        x=g[k][...,:3].reshape(-1,3).astype(int);m=np.ptp(x,1)<=4;v=x[m].mean(1);v=v[(v>12)&(v<243)]
        if len(v)>40 and m.mean()<.97:
            c=lambda a,b:((v>=a)&(v<b)).mean();r=c(126,130)/max(1e-3,(c(114,126)+c(130,142))/6);print(k,"grey share %.2f, mid greys %d, pile at 128 x%.1f"%(m.mean(),len(v),r)) if r>1.6 else None
