#!/usr/bin/env python3
"""LEE: are its grey areas the same coloured picture with the colour taken out? python3 -I 10_lee_desaturate.py LEE_RGB.npz OUT.png
Tries seven ways to turn colour into grey. (1) spread of grey levels: colours turned grey against the greys already there (largest gap between the two cumulative curves);
(2) across borders: smooth red shades next to greys, up to 4 cells away in the same row or column. Then draws LEE as saved | which cells are grey | all of it turned grey by the best rule."""
import sys,numpy as np
from PIL import Image
z=np.load(sys.argv[1]);n=z["n"];A=np.full((128*128,3),np.nan);A[n]=z["rgb"];A=A.reshape(128,128,3);ok=~np.isnan(A[...,0]);R=np.nan_to_num(A,nan=0)
F={"lightness (max+min)/2":lambda c:(c.max(-1)+c.min(-1))/2,"average":lambda c:c.mean(-1),"luma 601":lambda c:c@[.299,.587,.114],"luma 709":lambda c:c@[.2126,.7152,.0722],"max":lambda c:c.max(-1),"min":lambda c:c.min(-1),"green only":lambda c:c[...,1]}
grey=ok&(np.ptp(R,2)<=6);colr=ok&(np.ptp(R,2)>40);mid=lambda v:v[v<248]
g=mid(R[grey].mean(1));print("grey cells",grey.sum(),"coloured",colr.sum(),"grey share exactly 127-129",round((np.abs(g-128)<=1.5).mean(),3),"below 120",round((g<120).mean(),3))
red=colr&(R[...,0]>245)&(np.abs(R[...,1]-R[...,2])<8);P=[]
for y,x in np.argwhere(red):
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        b=(y-dy,x-dx)
        if not(0<=b[0]<128 and 0<=b[1]<128 and red[b] and abs(R[b][1]-R[y,x,1])<12): continue           # smooth on the red side
        for k in range(1,6):
            q=(y+k*dy,x+k*dx);q2=(q[0]+dy,q[1]+dx)
            if not(0<=q2[0]<128 and 0<=q2[1]<128): break
            if grey[q]:
                if grey[q2] and abs(R[q][0]-R[q2][0])<12 and R[q][0]<248: P.append((R[y,x],R[q][0]))
                break
C=np.array([p[0] for p in P]);G=np.array([p[1] for p in P]);print(len(P),"border pairs");t=np.arange(0,249)
rng=np.random.default_rng(0)
for k,f in F.items():
    v=mid(f(R[colr]));gap=np.abs((v[:,None]<=t).mean(0)-(g[:,None]<=t).mean(0)).max();d=np.abs(f(C)-G);sh=[np.median(np.abs(f(C)-rng.permutation(G))) for _ in range(1000)]
    print(f"{k:22s} spread gap {gap:.2f} | at 127-129 {(np.abs(v-128)<=1.5).mean():.2f} | border pairs: median error {np.median(d):.0f}, signed {np.median(f(C)-G):+.0f}, pairs shuffled {np.mean(sh):.0f} (min {min(sh):.0f})")
B=np.repeat(F["lightness (max+min)/2"](R)[...,None],3,2);M=np.where(grey[...,None],(190,190,190),np.where(colr[...,None],(230,70,160),(255,255,255)))
M=np.where((ok&(R.min(2)>248))[...,None],(255,255,255),M);o=[]
for p in(R,M,B): q=p.copy();q[~ok]=(60,60,90);o+=[q,np.full((128,3,3),(60,60,90))]
im=np.concatenate(o[:-1],1).round().astype(np.uint8);Image.fromarray(im).resize((im.shape[1]*5,640),0).save(sys.argv[2])
q=B.copy();q[~ok]=(60,60,90);Image.fromarray(q.astype(np.uint8)).resize((1024,1024),0).save(sys.argv[2].replace(".png","-large.png"))
