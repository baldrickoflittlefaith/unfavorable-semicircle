import numpy as np
t=np.array([416.89,738.27,1024.67,2108.17,4128.66,12075.56,15605.84,17072.6,22414.37,22832.21,23137.91,23584.70,23932.0]); n=len(t)
f=np.linspace(1/20000,1/5,400000); z=np.array([abs(np.exp(2j*np.pi*t*q).sum())**2/n for q in f]); i=z.argsort()[::-1][:5]
M=(f[-1]-f[0])*(t[-1]-t[0]); print("best periods",[(round(1/f[k],2),round(z[k],2)) for k in i],"p after ~%d trials: %.2f"%(M,1-(1-np.exp(-z.max()))**M))
print("gaps",np.diff(t).round(1)); print("frac of 35000",(t/35000).round(4)); print("pixel (30 fps) ",[(int(q*30)%1024,int(q*30)//1024) for q in t])
print("chance all 13 in first 68%% : %.4f"%((23932/35000)**13))
