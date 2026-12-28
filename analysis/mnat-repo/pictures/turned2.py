"HARVEST, top left panel: what stands in the second picture where the first is black? Run from the project folder."
import sys;sys.path.insert(0,__file__.rpartition("/")[0])
from turned import *
P1,P2=panel();a=P1.mean(2);raw=panel()[0].max(2);dark=(raw<16).astype(float)
b=P2.mean(2);print("first picture black at %.3f of the places; there the second is lit (over 40) at %.3f"%(dark.mean(),(P2.max(2)[dark>0]>40).mean()))
A=gaussian_filter(a,1);wt=gaussian_filter(dark,1);B=gaussian_filter(b*dark,1)/np.maximum(wt,1e-3);M=(dark>0)&(wt>.3);M=M.astype(float)
L=M.copy();L[:,94:]=0
def scan(ang,m,least,**k): return sorted((ncc(*turned(A,d,**k),B,m,least)+(d,) for d in ang),reverse=True)
sh=lambda x:(round(float(x[0]),3),"angle",float(x[4]),"shift",int(x[1]),int(x[2]),"places",int(x[3]))
R=range(-180,180,1)
for mir in (False,True):
    s=scan(R,M,.35*M.sum(),mirror=mir);print("mirrored" if mir else "as it is",*[sh(x) for x in s[:3]],"best more than 5 degrees off:",sh(next(x for x in s if abs(x[4]-s[0][4])>5)))
    if not mir:
        for nm,m in (("left half",L),("right half",M-L)): print("  ",nm,*[sh(x) for x in scan(R,m,.35*m.sum())[:2]])
