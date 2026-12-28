"Pull the classes apart: does each smooth picture follow the rest?   python -B analysis/weaves/apart.py PICS.npz OUTDIR"
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter as g
Z=np.load(sys.argv[1]); out=sys.argv[2]; pic=lambda k:Z[k].astype(np.float32)
G=pic("GOLDEN-2022"); H=pic("HARVEST")[:,np.arange(750)%15!=8]
Q={"GOLDEN TL":G[:376,:384],"GOLDEN TR":G[:376,386:],"GOLDEN BL":G[386:674,:384],"GOLDEN BR":G[386:674,386:],"GOLDEN strip":G[676:],"HARVEST TL":H[138:320,:372],"HARVEST flag":H[2:138,:372],"HARVEST TR":H[2:288,376:],"HARVEST bottom":H[330:626,:630]}
for k in ("BROTHER","JALVINSACH","FOND","BROAD","RAPID","CLEAN","DIAGONAL","LOCK","BRILL","DUAL"): Q[k]=pic(k)
def sm(b,m,s=3.): return g(b*m,s)/np.maximum(g(m.astype(np.float32),s),1e-4)
def cc(a,b): a=a-g(a,24);b=b-g(b,24); return np.corrcoef(a[4:-4,4:-4].ravel(),b[4:-4,4:-4].ravel())[0,1]
print("smooth brightness of one class against the other three together, 2 x 2 classes (even-even, even-odd, odd-even, odd-odd); then even rows against odd rows, even columns against odd | mean brightness by class")
for k,a in Q.items():
    ok=a[...,0]>=0; b=np.where(ok,a.max(2),0); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; c=(y%2)*2+x%2; f=lambda m:sm(b,m&ok)
    print("%-15s"%k,*["%.2f"%cc(f(c==i),f(c!=i)) for i in range(4)],"| rows %.2f columns %.2f |"%(cc(f(y%2==0),f(y%2==1)),cc(f(x%2==0),f(x%2==1))),*["%.0f"%b[(c==i)&ok].mean() for i in range(4)],"| rows, columns mod 4:",*["%.0f"%b[(y%4==i)&ok].mean() for i in range(4)],"/",*["%.0f"%b[(x%4==i)&ok].mean() for i in range(4)])
