"""Test 6"""
import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
Y=np.load(o+"/yuv.npy"); St=np.load(o+"/steps.npy"); X=rounds(unwaved(Y)); Q=rounds(St)
t=np.arange(len(Y)); B=np.c_[np.ones(len(Y)),np.cos(2*np.pi*t/342.5),np.sin(2*np.pi*t/342.5)]; c=np.linalg.lstsq(B,Y,rcond=None)[0]; print("wave size in Y U V",np.hypot(c[1],c[2]).round(2))
p=np.load(o+"/pairs.npy"); a,b,s=p[:,0].astype(int),p[:,1].astype(int),p[:,2]; k=(b-a>=120)&(s>13); a,b=a[k],b[k]; D=X[:,a]-X[:,b]; print(len(a),"pairs over 120 apart")
for i,n in enumerate("YUV"):
    d=np.abs(D[:,:,i]).ravel(); print(n,"quantiles 10 25 50 75 90 97",np.quantile(d,[.1,.25,.5,.75,.9,.97]).round(2),"hist by 1 level",np.histogram(d,np.arange(0,31))[0].tolist())
d=D.reshape(-1,3); print("correlation of dY dU dV",np.corrcoef(d.T).round(2).tolist()); print("cov",np.cov(d.T).round(1).tolist())
q=np.maximum(Q[:,a,1],Q[:,b,1]).ravel(); 
for l,h in zip(np.quantile(q,[0,.25,.5,.75]),np.quantile(q,[.25,.5,.75,1])): m=(q>=l)&(q<=h); print("UV step",l,"to",h,m.sum(),"median |dU| |dV| |dY|",np.median(np.abs(d[m]),0)[[1,2,0]].round(2))
f=turn(X[5],X[0]); r=X[0]-f(X[5]); print("round1-6 residual in YUV after own turn, sd",r.std(0).round(1), "abs quantiles",np.quantile(np.abs(r),[.25,.5,.75,.9],0).round(1).tolist())
