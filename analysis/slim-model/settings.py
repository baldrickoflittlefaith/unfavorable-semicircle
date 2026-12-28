"""Test 1: which places in the cube, depths and scales fit the list.   nice PYTHON -B analysis/slim-model/settings.py   (from the project folder)"""
import sys,itertools,numpy as np; sys.path.insert(0,"analysis/blender-remesh"); import remesh as RM
I=np.loadtxt("analysis/slim-mesh/inside.csv",delimiter=",",skiprows=1,dtype=int); c=np.loadtxt("analysis/slim-mesh/corners.csv",delimiter=",",skiprows=1,dtype=int)[:,1:]
def order(D,sh):
    "corner order for the solid moved by sh in a cube of 2^D: rank of boxes, first direction slowest"
    P=c+sh; k=np.zeros(len(P),int)
    for b in range(D-1,-1,-1):
        for a in range(3): k=k*2+(P[:,a]>>b&1)
    return k
lo,hi=I.min(0),I.max(0); print("inside points from",lo,"to",hi,"on the grid lines 0 to 32"); rec=c.min(0); print("boxes from",c.min(0),"to",c.max(0),"size",np.ptp(c,axis=0)+1)
for D in (5,6,7):
    n=2**D; good=[]
    for s in itertools.product(*[range(-c[:,a].min(),n-c[:,a].max()) for a in range(3)]):
        k=order(D,np.array(s)); w=(np.diff(k)<0).sum()
        if w==0: good.append(s)
    print("depth",D,"places tried",np.prod([n-np.ptp(c[:,a]) for a in range(3)]),"with every corner in order:",len(good),good[:12])
    for s in good:
        if np.abs(np.array(s)).max()==0 or len(good)<9:
            a,b=lo+s,hi+s; mid=n/2; need=2*np.maximum(mid-a,b-mid)      # least length of the model's box in each direction
            short=np.where(mid-a>b-mid,mid-a-(b-mid),b-mid-(mid-a)); side=np.where(mid-a>b-mid,"high","low")
            print("  shift",s,": middle of the solid",(a+b)/2,"middle of the cube",mid,"| box of a complete model at least",need,"boxes; least Scale",round(float(need.max()/n),3),"| unfilled on side",list(zip("xyz",side,short.tolist())))
            print("   if the longest side is Scale 0.9 x",n,"=",.9*n,"boxes, it runs from",mid-.45*n,"to",mid+.45*n)
