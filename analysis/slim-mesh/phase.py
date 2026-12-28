import sys; sys.path.insert(0,"analysis/slim-mesh"); o=sys.argv[1]
from common import *
e=np.load(o+"/err.npy"); t=np.where(~np.isnan(e))[0]; y=e[t]
def F(T,n=48): b=((t%T)/T*n).astype(int); c=np.bincount(b,minlength=n); m=np.bincount(b,y-y.mean(),n); return (m**2/c).sum()/n/y.var()
Ts=np.arange(340,345,.02); f=[F(T) for T in Ts]; T=Ts[int(np.argmax(f))]; print("best period",T.round(2),max(f)); 
yuv=np.load(o+"/yuv.npy"); rgb=np.load(o+"/rgb.npy"); n=48; ph=(np.arange(len(yuv))%T)/T*n; b=ph.astype(int)
print("bin: median error | mean Y U V | sd Y U V")
for i in range(n): k=b==i; print(f"{i:3d} {np.expm1(np.median(y[b[t]==i])):6.1f} {np.expm1(np.quantile(y[b[t]==i],.1)):6.1f} {np.expm1(np.quantile(y[b[t]==i],.9)):6.1f} |",yuv[k].mean(0).round(1),yuv[k].std(0).round(1))
