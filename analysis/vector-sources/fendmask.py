"""FEND's dark shape from its third chart, and the same step for an imitation. mask(picture 100 x 100) -> True where dark"""
import numpy as np; from scipy import ndimage as nd
def mask(a):
    h,w=a.shape; y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; B=np.stack([x**i*y**j for i in range(3) for j in range(3-i)],-1).reshape(h*w,-1); v=a.ravel(); k=v>np.percentile(v,40)
    for _ in range(15): c=np.linalg.lstsq(B[k],v[k],rcond=None)[0]; r=v-B@c; k=r>-15
    d=-r.reshape(h,w); t=np.percentile(d,98)/2; m=nd.gaussian_filter(d,.6)>t; L,n=nd.label(m); s=nd.sum(m,L,range(1,n+1)); return np.isin(L,[i+1 for i in range(n) if s[i]>=6]),d
