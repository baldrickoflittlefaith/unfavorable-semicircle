"""Half A: maps of mixed (white) and plain (black) grey pixels, coloured pixels, dark tints   -> maps.png"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
from PIL import Image
TP=np.rot90(P); z=5
g=A&(K>=0)&(cls(P)!=1)&(cls(TP)!=1)&(cls(TP)>=0)&(cls(P)!=cls(TP)); c=A&(K>=0)&(cls(P)==1)&(cls(TP)!=1)
def im(f): return np.asarray(Image.fromarray(f.astype(np.uint8)).resize((n*z,n*z),0))
def panel(L):
    f=np.full((n,n,3),110,np.uint8)
    for m,col in L: f[m]=col
    return im(f)
full=(K==1)&((C.min(-1)==C.max(-1))); part=(K==1)&~full
p1=panel([(g&(K==0)&(cls(P)==0),(0,0,0)),(g&(K==0)&(cls(P)==2),(70,0,0)),(g&full&(cls(P)==0),(255,255,255)),(g&full&(cls(P)==2),(255,200,0)),(g&part,(0,160,255))])
p2=panel([(c&(K==0),(0,0,0)),(c&(K==2),(255,255,255))])
p3=panel([(A&(cls(P)==1),(255,0,255)),(A&(cls(P)==0),(0,0,0)),(A&(cls(P)==2),(255,255,255))])
Image.fromarray(np.concatenate([p1,p2,p3],1)).save("analysis/turned-cause/maps.png")
