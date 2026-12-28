import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
e=np.load(o+"/err.npy"); N=len(e); y=np.where(np.isnan(e),np.nan,e); lo,hi=np.log1p(5.0),np.log1p(11.8); z=np.nan_to_num(y-(lo+hi)/2); C=np.r_[0,np.cumsum(z)]
T=342.48; res=[]
for c in range(int(N/T)-1):
    # clean run about [47.3/48 T, 19.5/48 T]: find start s and end f of the clean run
    s0=int((c+47.3/48)*T); f0=int((c+1+19.5/48)*T)
    if f0+60>N: break
    best=max(((-(C[f]-C[s])*2+(C[f0+60]-C[s0-60]),s,f) for s in range(s0-45,s0+46) for f in range(f0-45,f0+46)),key=lambda q:q[0]); res.append((c,best[1],best[2]))
r=np.array(res); s,f=r[:,1],r[:,2]; k=np.arange(len(r))
for nm,v in (("start",s),("end",f)): p=np.polyfit(k,v,1); d=v-np.polyval(p,k); print(nm,"slope",p.round(3),"scatter: median |d|",np.median(abs(d)).round(1),"by quarter median",[np.median(q).round(1) for q in np.array_split(d,8)])
print("length of clean run: quantiles",np.quantile(f-s,[.05,.25,.5,.75,.95])); print("first starts",s[:12].tolist(),"ends",f[:12].tolist())
# finer: average error around the fitted switches
for nm,v in (("start",s),("end",f)): 
    p=np.polyval(np.polyfit(k,v,1),k).round().astype(int); print(nm,[round(float(np.expm1(np.nanmean(y[np.clip(p+i,0,N-1)]))),1) for i in range(-40,41,4)])
np.save(o+"/switch.npy",r)
