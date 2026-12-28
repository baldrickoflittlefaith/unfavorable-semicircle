# How many layers has DUAL?  Points pile up at the depth of each flat sheet.   usage: python count.py OUT.png > count.txt
# Peak rule, fixed before looking: smooth by 2 levels; a sheet = a peak standing at least 1/4 of the median height above the dips beside it. Shown for 1/8 and 1/2 too.
import sys,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
from scipy.ndimage import gaussian_filter1d as g1
from scipy.signal import find_peaks
P=np.array(Image.open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(int); P=P[P.max(1)>6]
fig,ax=plt.subplots(3,1,figsize=(13,8),sharex=True)
for a,c in ((2,"blue"),(0,"red"),(1,"green")):
    h=np.bincount(P[:,a],minlength=256).astype(float); s=g1(h,2,mode="nearest"); md=np.median(s); q=np.r_[0,s,0]; print(c,"median height %.0f points a level; tallest %.0f (%.1f times)"%(md,s.max(),s.max()/md))
    for f in (.125,.25,.5): k,i=find_peaks(q,prominence=f*md); print("   peaks standing %.3f: %d at"%(f,len(k)),[(int(x)-1,round(float(p/md),1)) for x,p in zip(k,i["prominences"])])
    x=ax["blue red green".split().index(c)]; x.fill_between(range(256),s,color="#2a78d6"); k,_=find_peaks(q,prominence=.25*md); x.plot(k-1,q[k],"o",color="#111",ms=5); [x.annotate(str(int(j)-1),(j-1,q[j]),xytext=(0,5),textcoords="offset points",ha="center",fontsize=9) for j in k]; x.set_ylabel(c+": points"); x.set_ylim(0,None)
ax[2].set_xlabel("level, 0 to 255. For blue, 0 is the front of the face"); plt.tight_layout(); plt.savefig(sys.argv[1],dpi=90)
