"Second route, step 1: land mask of Europe by its own polygon filling (even-odd rule, 0.05 degree). usage: second_mask.py NE50 OUT.png"
import sys, json, numpy as np
from PIL import Image
LO,HI,BO,TO,ST=-45.,50.,20.,76.,.05
lat=np.arange(TO-ST/2,BO,-ST); n=round((HI-LO)/ST)
def fill(name):
    m=np.zeros((len(lat),n),bool)
    for f in json.load(open(f"{sys.argv[1]}/{name}.geojson"))["features"]:
        g=f["geometry"]; polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
        for rings in polys:
            hits=[[] for _ in lat]
            for ring in rings:
                P=np.array([q[:2] for q in ring],float)
                for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]):
                    if y0==y1 or max(y0,y1)<BO or min(y0,y1)>TO: continue
                    a,b=max(0,int(np.ceil((TO-ST/2-max(y0,y1))/ST))),min(len(lat)-1,int(np.floor((TO-ST/2-min(y0,y1))/ST)))
                    for i in range(a,b+1):
                        y=lat[i]
                        if (y0<=y)!=(y1<=y): hits[i].append(x0+(y-y0)*(x1-x0)/(y1-y0))
            for i,h in enumerate(hits):
                h.sort()
                for a,b in zip(h[::2],h[1::2]): m[i,max(0,int(np.ceil((a-LO)/ST-.5))):max(0,int(np.floor((b-LO)/ST-.5))+1)]=True
    return m
Image.fromarray(fill("land")&~fill("lakes")).save(sys.argv[2],optimize=True)
