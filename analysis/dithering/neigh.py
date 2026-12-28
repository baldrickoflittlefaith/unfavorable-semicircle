"Shared: smooth estimate, fit/test squares, pair measures."
import sys;sys.path.insert(0,"analysis/dithering")
from load import *
from scipy.ndimage import gaussian_filter
def dots(a):
    m=a>40; return np.dstack([m,m.any(2)]).astype(np.float32)
def smooth(x,s):
    w=gaussian_filter(np.ones(x.shape[:2],np.float32),s,mode="constant")
    return np.dstack([gaussian_filter(x[...,k].astype(np.float32),s,mode="constant")/w for k in range(x.shape[2])])
def squares(h,w,seed=1,b=32):
    r=np.random.default_rng(seed); n=(-(-h//b),-(-w//b)); q=r.permutation(n[0]*n[1]).reshape(n)%2==0
    return np.kron(q,np.ones((b,b),bool))[:h,:w]
OFF=[(dy,dx) for dy in range(7) for dx in range(-6,7) if (dy>0 or dx>0)]   # 6 + 6*13 = 84
def pairs(m,s,sel):
    "list of (both on)/(expected if independent): 84 x 4, then 3 colour pairs x 5 places. Too few expected pairs (<150): NaN"
    h,w=sel.shape; out=[]
    def one(a,b,sa,sb,dy,dx):
        y=slice(0,h-dy); y2=slice(dy,h); x=slice(max(0,-dx),w-max(0,dx)); x2=slice(max(0,dx),w-max(0,-dx)); q=sel[y,x]
        e=(sa[y,x]*sb[y2,x2])[q].sum(); return (a[y,x]*b[y2,x2])[q].sum()/e if e>150 else np.nan
    for k in range(4): out+=[one(m[...,k],m[...,k],s[...,k],s[...,k],*o) for o in OFF]
    for i,j in ((0,1),(1,2),(0,2)): out+=[one(m[...,i],m[...,j],s[...,i],s[...,j],*o) for o in ((0,0),(0,1),(1,0),(1,1),(1,-1))]
    return np.array(out)
gap=lambda a,b:float(np.sqrt(np.nanmean((a-b)**2)))
