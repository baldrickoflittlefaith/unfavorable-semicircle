"A: which palette?"
import sys;sys.path.insert(0,"analysis/dithering")
from load import *
from itertools import product
C=lambda l:np.array(list(product(l,repeat=3)))
win48="FF8080 FFFF80 80FF80 00FF80 80FFFF 0080FF FF80C0 FF80FF FF0000 FFFF00 80FF00 00FF40 00FFFF 0080C0 8080C0 FF00FF 804040 FF8040 00FF00 008080 004080 8080FF 800040 FF0080 800000 FF8000 008000 008040 0000FF 0000A0 800080 8000FF 400000 804000 004000 004040 000080 000040 400040 400080 000000 808000 808040 808080 408080 C0C0C0 400040 FFFFFF"
h=lambda s:np.array([[int(x[i:i+2],16) for i in (0,2,4)] for x in s.split()])
PAL={"8 pure":C([0,255]),"16 VGA":np.r_[C([0,128]),C([0,255]),[[192]*3]],"27":C([0,128,255]),"64":C([0,85,170,255]),"216":C(range(0,256,51)),"48 box":h(win48)}
if __name__=="__main__":
    print("panel | not black | "+" | ".join(PAL)+" | different colours | commonest, % of not-black")
    for k,a in P.items():
        q=a.reshape(-1,3).astype(int);q=q[q.max(1)>24]
        s=[(np.abs(q[:,None]-p[None]).max(2).min(1)<=3).mean() for p in PAL.values()]
        u,c=np.unique(q,axis=0,return_counts=True);o=c.argsort()[::-1][:14]
        print(k,"| %.3f | "%(len(q)/a[...,0].size)+" | ".join("%.3f"%x for x in s),"|",len(u),"|"," ".join("%d,%d,%d:%.1f"%(*u[i],100*c[i]/len(q)) for i in o))
