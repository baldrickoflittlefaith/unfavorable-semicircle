"""Separate the FEND shape from its colour gradient. usage: fend_mask.py fend3.png out.png
Fits a smooth (cubic) colour gradient to the border of the block and shows how far each pixel falls from it."""
import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1]).astype(np.float64); h,w=a.shape[:2]; y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; B=np.stack([x**i*y**j for i in range(4) for j in range(4-i)],-1).reshape(h*w,-1); b=a[...,0].ravel(); k=np.ones(h*w,bool)
for _ in range(15): c=np.linalg.lstsq(B[k],b[k],rcond=None)[0]; r=b-B@c; k=r>-12
d=np.clip(-r.reshape(h,w),0,None); print('share of block covered',(d>40).mean()); cv2.imwrite(sys.argv[2],np.clip(255-d*255/np.percentile(d,98),0,255).astype(np.uint8))
