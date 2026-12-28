"""Smoothed views of LOCK, plain and gamma-raised, and unrolled around three centres. usage: lock_views.py june_22_LOCK_version.png out.png"""
import sys,numpy as np,cv2
im=cv2.imread(sys.argv[1]).astype(np.float32); g=im.max(2)
s=cv2.GaussianBlur(g,(0,0),1.5); 
def n(a): a=a/np.percentile(a,99.7); return np.clip(a*255,0,255).astype(np.uint8)
v=[n(g),n(s),n(s**.45)]
cv=[]
for c in ((137,117),(150,100),(125,125)): cv.append(cv2.rotate(cv2.warpPolar(n(s**.45),(125,250),c,125,cv2.WARP_POLAR_LINEAR),cv2.ROTATE_90_COUNTERCLOCKWISE))
top=np.hstack([cv2.resize(x,(600,600),interpolation=cv2.INTER_CUBIC) for x in v]); bot=np.hstack([cv2.resize(x,(600,300)) for x in cv]); cv2.imwrite(sys.argv[2],np.vstack([top,bot]))
