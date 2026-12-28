"""BROTHER without its 16 surplus colours, 512 x 512: how alike are opposite edges at each slide, and neighbouring lines inside?
First = the first colour of videos 16 to 31 is left out (the layout that surplus.py supports). Last = the last one instead.
python3 -B analysis/brother-tile/exact.py > analysis/brother-tile/exact.txt"""
import re,sys,numpy as np
from pathlib import Path
sys.path[:0]=["analysis/pictures-study","analysis/brother-texture"]
from pic import load; from unrate import source_index,fit
F=sorted((f for f in Path("viewer/composites/series").glob("brother-*.rgb") if f.stem!="brother-2b"),key=lambda f:int(re.search(r"\d+",f.stem)[0])); V=[]
for f in F:
    x=load([f]); w,ph,_=fit(x,23); s=source_index(len(x),23,ph); s-=s[0]; m=np.bincount(s); V.append(np.stack([np.bincount(s,x[:,c])/m for c in range(3)],1))
c=lambda a,b:float(np.corrcoef(a,b)[0,1])
def show(n,x):
    g=np.log1p(x.reshape(512,512,3).sum(2))
    for nm,a in (("top-bottom",g),("left-right",g.T)):
        ins={s:round(float(np.median([c(a[i],np.roll(a[i+1],s)) for i in range(511)])),3) for s in range(-3,4)}
        e=np.array([c(a[-1],np.roll(a[0],s)) for s in range(512)])
        print(n,nm,"edges",{s:round(float(e[s]),3) for s in range(-3,4)},"inside, by shift",ins,"as good as no shift",round(float((e>=e[0]).mean()),4))
show("first dropped",np.concatenate([v[1:] if i>15 else v for i,v in enumerate(V)]))
show("last dropped",np.concatenate([v[:-1] if i>15 else v for i,v in enumerate(V)]))
