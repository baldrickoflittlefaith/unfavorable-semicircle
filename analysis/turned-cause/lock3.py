"""Half A: is the return on few pixels in full or on all a little?  -> lock3.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from lib import *
a=np.maximum(video("lock"),0); m=HALF; b=a.max(2); s=surround(b)
np.set_printoptions(suppress=True,linewidth=200,precision=3)
print("colours of 24 bright pixels in A"); w=np.argwhere(m&(s>60)&np.isfinite(b)); print(a[tuple(w[np.random.default_rng(3).choice(len(w),24,False)].T)].round())
print("value histogram of single channels, all frames (steps of 8)",np.histogram(a[np.isfinite(a)],np.arange(0,265,8))[0])
print("same, smallest channel / largest, bright pixels", np.histogram((a.min(2)/np.maximum(b,1))[(b>40)],20,(0,1))[0])
ch=a/np.maximum(a.sum(2,keepdims=True),1); 
def moved(q,d): return np.roll(q,d,(0,1))
null=[(i,j) for i in range(-6,7) for j in range(-6,7) if max(abs(i),abs(j))>1]
for lo in (15,30,60):
    k=m&(b>lo); q=np.rot90(ch); kb=np.rot90(b)>lo; e=np.array([0,.01,.02,.03,.05,.08,.12,.2,.3,.5,2]); f=lambda d:(lambda K:np.histogram(np.sqrt(((ch-moved(q,d))**2).sum(2))[K],e)[0]/K.sum())(k&moved(kb,d)&np.isfinite(moved(q,d)[...,0]))
    F0=f((0,0)); R=np.array([f(d) for d in null]); print("colour distance to the turned pixel, both over",lo,"pairs",(k&kb).sum(),"\n   edges",e,"\n   here     ",F0,"\n   elsewhere",R.mean(0),"\n   errors   ",((F0-R.mean(0))/R.std(0)).round(1))
r=np.where(s[...,None]>15,np.log((a+4)/(s[...,None]+4)),np.nan); r-=np.nanmean(r,(0,1)); c=np.rot90(r); k=m&np.isfinite(r[...,0])&np.isfinite(c[...,0])
print("mean of own relative grain by the turned one's, tenths (R, G, B)")
for i in range(3): o=np.argsort(c[k][:,i]); print("  ",*["%.2f>%.3f"%(c[k][j,i].mean(),r[k][j,i].mean()) for j in np.array_split(o,10)])
print("product by strength of both: share of the covariance in the top 1, 5, 20% of |x c|"); 
for i in range(3): p=r[k][:,i]*c[k][:,i]; o=np.sort(abs(p))[::-1]; print("  ",[(t,round(p[abs(p)>=o[int(len(p)*t)]].sum()/p.sum(),2)) for t in(.01,.05,.2,.5)])
