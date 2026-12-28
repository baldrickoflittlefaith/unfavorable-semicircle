"Do the classes fall into families? Smooth brightness of rows (columns) i mod 4 against j mod 4. In one picture every pair follows alike; in a weave 0 goes with 2 and 1 with 3.   python -B analysis/weaves/families.py PICS.npz"
import numpy as np, sys
from scipy.ndimage import gaussian_filter as g
Z=np.load(sys.argv[1]); pic=lambda k:Z[k].astype(np.float32)
G=pic("GOLDEN-2022"); H=pic("HARVEST")[:,np.arange(750)%15!=8]
Q={"GOLDEN TL":G[:376,:384],"GOLDEN TR":G[:376,386:],"GOLDEN BL":G[386:674,:384],"GOLDEN BR":G[386:674,386:],"GOLDEN strip":G[676:],"HARVEST TL":H[138:320,:372],"HARVEST flag":H[2:138,:372],"HARVEST TR":H[2:288,376:],"HARVEST bottom":H[330:626,:630],"JALVINSACH":pic("JALVINSACH")[4:]}
for k in ("BROTHER","CLEAN","BROAD","RAPID","FOND","DUAL","DIAGONAL","LOCK","LOCK-video","BRILL","BRINE","PORT","RUN","NODE","CFO","GEN","FORM","~SLIM"): Q[k]=pic(k)
print("likeness of smooth pictures (4 pixels, broad light over 24 taken off): same family (0 with 2, 1 with 3) | other (0-1, 0-3, 1-2, 2-3); rows, then columns, then both: odd-odd places split in two, against the split rest")
def cc(a,b): a=a-g(a,24.);b=b-g(b,24.); return np.corrcoef(a[4:-4,4:-4].ravel(),b[4:-4,4:-4].ravel())[0,1]
for k,a in Q.items():
    ok=a[...,0]>=0; b=np.where(ok,a.max(2),0); y,x=np.mgrid[:a.shape[0],:a.shape[1]]
    f=lambda m:g(b*(m&ok),4.)/np.maximum(g((m&ok).astype(np.float32),4.),1e-4); r="%-15s"%k
    for v in (y,x):
        F=[f(v%4==i) for i in range(4)]; r+=" | same %.2f %.2f other %.2f %.2f %.2f %.2f"%(cc(F[0],F[2]),cc(F[1],F[3]),cc(F[0],F[1]),cc(F[0],F[3]),cc(F[1],F[2]),cc(F[2],F[3]))
    h=(y//2+x//2)%2; o=(y%2==1)&(x%2==1); A=[f(o&(h==i)) for i in (0,1)]; B=[f(~o&(h==i)) for i in (0,1)]; r+=" | odd-odd: grid with itself %.2f, rest with itself %.2f, across %.2f"%(cc(*A),cc(*B),(cc(A[0],B[1])+cc(A[1],B[0]))/2); print(r)
