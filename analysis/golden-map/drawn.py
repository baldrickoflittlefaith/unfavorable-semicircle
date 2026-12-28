"Real maps drawn by this project as dots like the panel's (ours, for testing the search). usage: drawn.py SHAPES.npz EARTH.npz OUT.npz TRUTH.json"
import sys, json, math, numpy as np, torch
from lib import *
import shapes as S
sf,wf,out,tf=sys.argv[1:5]; W=World(wf); X,Y,ny,nx=cells(1); rng=np.random.default_rng(7)
panel=S.P["PANEL"]; red=(panel[...,0]>64)&(panel[...,1]<64)&(panel[...,2]<64)
# name, lon, lat, width km
PL=[("Britain",-3,54.5,1000),("Italy and Balkans",16,42,1500),("Caribbean",-75,20,2500),("Japan and Korea",134,38,2500),("Scandinavia and Baltic",17,60,2500),
    ("Middle East",48,27,4000),("Europe",13,50,4500),("South-east Asia",115,3,6000),("North America",-95,48,9000),("Atlantic and four continents",-20,30,16000)]
Z={}; truth={}
for bent in (0,1):
    for i,(n,lo,la,w) in enumerate(PL):
        a=math.radians(rng.uniform(-15,15)); x,y=X.clone(),Y.clone(); b=None
        if bent:
            b=[rng.uniform(-.1,.1),rng.uniform(-.1,.1),*rng.uniform(-.2,.2,6)*.7]; x,y=bend(x,y,torch.tensor([b],device=dev,dtype=torch.float32)); x,y=x[0],y[0]
        proj=("equal-area","mercator","plate","conic")[i%4] if w<9000 else ("equal-area","orthographic" if w<12000 else "plate")[i%2]
        u,v=turn(x[None]*w,y[None]*w,torch.tensor([[a]],device=dev)); L=W.sample(W.blur(max(w/nx,12.),w),*place(proj,torch.tensor([[math.radians(lo)]],device=dev),torch.tensor([[math.radians(la)]],device=dev),u,v))[0,0].view(ny,nx).cpu().numpy()
        d=rng.random((ny,nx)); m=np.where(L>.5,d<.1,d<.0013); p=panel.copy(); p[red]=0; p[m&(p.max(-1)<=64)]=(128,0,0)      # the panel's own green and blue dots stay on top
        t,*_=S.targets(p,True); k=("bent " if bent else "")+n; Z[k+"|T"]=np.array([q for q,_ in t],np.float32); Z[k+"|W"]=np.array([q for _,q in t],np.float32); Z[k+"|dots"]=m
        truth[k]=dict(lon=lo,lat=la,wide=w,turn=math.degrees(a),proj=proj,bend=b,land=float((L>.5).mean()))
np.savez_compressed(out,**Z); json.dump(truth,open(tf,"w"),indent=0); [print(k,v["proj"],v["wide"],"km, land",round(v["land"],2)) for k,v in truth.items()]
