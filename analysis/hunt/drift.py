import sys,csv,numpy as np
from PIL import Image
H=sys.argv[1]; z=np.load(H+"/pictures/tab.npz",allow_pickle=True); s=z["season"].astype(int); rgb=z["rgb"].astype(float); num=z["num"].astype(int)
def prep(x):
    k=np.ones(9)/9; x=np.stack([x[:,c]-np.convolve(np.pad(x[:,c],(200,200),"edge"),np.ones(401)/401,"valid") for c in range(3)],1); return x/ (x.std(0)+1e-9)
def local(x,lo,hi,win):
    n=len(x); L=np.arange(lo,hi+1); P=np.full((len(L),n),np.nan)
    for i,l in enumerate(L):
        d=-((x[l:]-x[:-l])**2).mean(1); c=np.convolve(d,np.ones(win)/win,"valid"); P[i,win//2:win//2+len(c)]=c
    return L,P
def report(name,x,lo,hi,win):
    x=prep(x); L,P=local(x,lo,hi,win); ov=np.nanmean(P,1); best=L[ov.argmax()]; pts=np.arange(win//2,len(x)-hi-win//2,win); loc=[]; con=[]
    for p in pts:
        c=P[:,p]
        if np.isnan(c).any(): continue
        loc.append(int(L[c.argmax()])); con.append((c.max()-np.median(c))/(c.std()+1e-9))
    print(name,"n",len(x),"overall best lag",best,"| local best lags along the season:",loc); return loc
b=np.flatnonzero(s==99); o=np.argsort(num[b]); b=b[o]; print("BRILL real gaps 116 in 29274 = %.2f per 1000-wide row"%(116/29.274))
report("BRILL (gaps closed up, real case)",rgb[b],985,1010,3000)
for k,lo,hi,w in((4,55,95,500),(5,55,95,500),(6,40,110,500),(7,60,95,500),(16,80,115,500),(17,80,115,450),(10,40,120,600)): report(f"season {k}",rgb[s==k],lo,hi,w)
