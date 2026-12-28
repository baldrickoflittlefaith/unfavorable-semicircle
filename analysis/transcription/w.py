import numpy as np,sys,glob,subprocess
def load(k):
    if "/" in k: return np.fromfile(f"composites/{k}.rgb",np.uint8).reshape(-1,3)
    fs=sorted(glob.glob(f"composites/{k}/*.rgb"),key=lambda f:int(f.split("/")[-1][:-4])); return np.concatenate([np.fromfile(f,np.uint8).reshape(-1,3) for f in fs])
def score(p,maxw=3000):
    y=p.astype(float); n=len(y); maxw=min(maxw,n//4)
    m=2*n; f=np.fft.rfft(y-y.mean(0),m,axis=0); ac=np.fft.irfft((abs(f)**2).sum(1),m)[:maxw+1]; ac/=np.arange(n,n-maxw-1,-1); ac/=ac[0]
    return ac
for k in sys.argv[2:]:
    p=load(k); ac=score(p); l=np.arange(len(ac)); 
    med=np.array([np.median(ac[max(1,i-25):i+26]) for i in l]); pr=ac-med
    pk=[i for i in range(8,len(ac)-1) if ac[i]>=ac[i-1] and ac[i]>=ac[i+1]]; pk.sort(key=lambda i:-pr[i])
    print(k,len(p),"mean",p.mean(0).round(1),"p99",np.percentile(p,99,axis=0),"| top",[(i,round(ac[i],2),round(pr[i],2)) for i in pk[:8]])
