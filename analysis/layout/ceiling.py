"""python3 -I ceiling.py tab.npz : local lag in blocks of 400 (peak and height in robust sds); the largest clear lag is a lower bound on row width"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1])
for s in (1,3,4,5,6,7,9,10,13,14,16,17):
    x=T['rgb'][T['season']==s].astype(float); n=len(x); k=401
    if n<800: k=201
    y=x-np.stack([np.convolve(np.pad(x[:,c],k//2,'edge'),np.ones(k)/k,'valid') for c in range(3)],1); y=y/np.sqrt((y**2).mean()); ks=np.ones(3)/3; y=np.stack([np.convolve(y[:,c],ks,'same') for c in range(3)],1); o=[]
    L=np.arange(20,161)
    for a in range(0,n-300,400):
        i=np.arange(a,min(n,a+400)); r=np.full(len(L),np.nan)
        for j,l in enumerate(L):
            m=i[i>=l]
            if len(m)>150: u,v=y[m],y[m-l]; r[j]=(u*v).sum()/np.sqrt((u*u).sum()*(v*v).sum())
        if np.isnan(r).all(): continue
        r2=np.convolve(np.nan_to_num(r,nan=np.nanmedian(r)),np.ones(3)/3,'same'); b=np.argmax(r2[1:-1])+1; med=np.nanmedian(r); mad=1.4826*np.nanmedian(abs(r-med)); z=(r2[b]-med)/mad; o.append(f"{a}:{L[b]}"+('*' if z>4.5 else '')+f"({r2[b]:.2f})")
    print(s,n,' '.join(o))
