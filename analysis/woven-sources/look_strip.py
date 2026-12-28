"What decides the strip's colours?   python -B analysis/woven-sources/look_strip.py PICS.npz"
from common import *
import sys
Z=np.load(sys.argv[1]); P=parts(Z); D=Z["DUAL"].astype(int); C=dict(black=(0,0,0),darkred=(128,0,0),purple=(128,0,128),grey=(128,)*3,olive=(128,128,0),white=(255,)*3,navy=(0,0,128),dkgreen=(0,128,0),teal=(0,128,128))
for n in ("GOLDEN strip, first","GOLDEN strip, second"):
    v,m,y0,x0,_=P[n]; h,wd=v.shape[:2]; d=D[y0:y0+h,x0:x0+wd]; lab=np.full((h,wd),-1)
    for i,c in enumerate(C.values()): lab[np.abs(v-np.array(c)).max(2)<=1]=i
    print("\n"+n,"| other colours %.3f"%(lab[m]<0).mean()); print("row  DUAL r g b (middle) | share of",list(C),"other")
    for y in range(h):
        if m[y].any(): l=lab[y][m[y]]; print(y0+y,np.median(d[y],0).astype(int),"|"," ".join("%.2f"%(l==i).mean() for i in range(len(C))),"%.2f"%(l<0).mean())
    for ci,cn in enumerate(("red","green","blue")):
        print("by DUAL's",cn)
        for k in range(0,256,16):
            s=m&(d[...,ci]//16*16==k)
            if s.sum()>150: l=lab[s]; print("  %3d n %5d |"%(k,s.sum())," ".join("%.2f"%(l==i).mean() for i in range(len(C))))
