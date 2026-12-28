# usage: python count.py OUTDIR > count.txt       CHECKS.txt, 2.  Same peak rule as dual-layers/count.py.
import sys; sys.path.insert(0,"analysis/dual-raw")
from rawdual import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d as g1
from scipy.signal import find_peaks
fig,ax=plt.subplots(3,1,figsize=(13,8.6)); LAY={1:16,2:37,3:59,4:88}
for a,c,S in ((2,"blue",(.85,1.5,2)),(0,"red",(1.6,2)),(1,"green",(1.6,2))):
    lo,hi=P[:,a].min(),P[:,a].max(); h=np.bincount(P[:,a],minlength=256).astype(float); print(c,"levels %d to %d; points at the first five %s and the last five %s"%(lo,hi,h[lo:lo+5].astype(int).tolist(),h[hi-4:hi+1].astype(int).tolist()))
    for sg in S:
        s=g1(h,sg,mode="constant"); md=np.median(s[lo:hi+1]); q=np.r_[0,s,0]
        for f in ((.125,.25,.5) if sg==S[0] else (.25,)): k,i=find_peaks(q,prominence=f*md); print("   smoothed %.2f, peaks standing %.3f: %d at"%(sg,f,len(k)),[(int(x)-1,round(float(p/md),2)) for x,p in zip(k,i["prominences"])])
    x=ax["blue red green".split().index(c)]; s=g1(h,S[0],mode="constant"); md=np.median(s[lo:hi+1]); x.fill_between(range(256),s,color={"blue":"#2a78d6","red":"#c4473a","green":"#3f8f4f"}[c]); q=np.r_[0,s,0]; k,_=find_peaks(q,prominence=.25*md); x.plot(k-1,q[k],"o",color="#111",ms=5)
    for j in k: x.annotate(str(int(j)-1),(j-1,q[j]),xytext=(0,5),textcoords="offset points",ha="center",fontsize=10)
    x.set_ylabel(c+": points"); x.set_ylim(0,s.max()*1.14); x.set_xlim(0,250); x.spines[["top","right"]].set_visible(False)
ax[0].set_title("DUAL's raw colors: how many points lie at each level",loc="left",fontsize=12); ax[0].text(128,s.max()*.0+ax[0].get_ylim()[1]*.6,"blue stops at 123",fontsize=10,color="#444"); ax[2].set_xlabel("level. For blue, low numbers are the front"); plt.tight_layout(); plt.savefig(sys.argv[1]+"/count-raw.png",dpi=90)
