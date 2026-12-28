"""Pictures, from certain facts only, and two descriptions.  python -B analysis/sn-dithering/figures.py"""
from load import *
from family import sm,main2
from explore import lag
from PIL import Image,ImageDraw
D="analysis/sn-dithering/";Z={"RATE":4,"BELT":2,"BROTHER":5}
def up(a,z,q=0): return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),q)
def side(n,L):
    w=sum(i.width for i in L)+12*(len(L)-1);W=Image.new("RGB",(w,L[0].height),(70,70,70));x=0
    for i in L:W.paste(i.convert("RGB"),(x,0));x+=i.width+12
    W.save(D+n+".png")
for n,d in S.items():
    r=d["red"].astype(float);z=Z[n];o=[]
    for s in ((1.5,3.) if n!="BELT" else (2.,4.)):
        x=sm(r,s);lo,hi=np.percentile(x,(1,99));o.append(up((x-lo)/(hi-lo)*255,z,Image.BICUBIC))
    side("fig-"+n.lower()+"-red-and-smooth",[up(r*255/38,z)]+o)
# BROTHER: the five kinds of pixel that are certain
d=S["BROTHER"];r,b=d["red"],d["b0"];C={(38,True):(255,128,0),(38,False):(255,235,235),(19,True):(90,110,0),(19,False):(110,150,255),(29,False):(192,192,192),(29,True):(255,0,255)}
im=np.zeros((100,100,3));print("BROTHER, certain kinds: red height, blue is 0:")
for k,v in C.items():m=(r==k[0])&(b==k[1]);im[m]=v;print("  ",k,m.sum())
im2=np.dstack([sm(im[...,k],1.5) for k in range(3)]);side("fig-brother-kinds",[up(im,5),up(im2,5,Image.BICUBIC)])
# the same link down the columns in the second channel's pictures?
import importlib.util
from PIL import Image as I
s=importlib.util.spec_from_file_location("dl","analysis/dithering/load.py");L=importlib.util.module_from_spec(s);s.loader.exec_module(L)
O=[(1,0),(2,0),(3,0),(4,0),(0,1),(0,2),(0,3),(0,4)];print("dots with themselves at (down, across)",O);print("BROTHER, dark dots",[round(float(lag((r==19).astype(np.float32),o)),2) for o in O])
for k,a in L.P.items():print(k,[round(float(lag((a.max(2)>40).astype(np.float32),o)),2) for o in O])
