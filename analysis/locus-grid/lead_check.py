# Written separately: strength of the reported grid in LOCUS copy 0, against the same points moved by up to 3 levels, and other videos.   python3 lead_check.py > lead_check.txt
import numpy as np,glob
f=sorted(glob.glob("viewer/composites/series/locus-*.rgb")); print(len(f),"files")
D=np.array([[.373,-.928,.001],[.144,.056,.988],[-.916,-.367,.162]]); per=[4.96,4.97,4.97]
def pts(p,n=262050*6): a=np.fromfile(p,"u1",count=n*3).reshape(-1,3)[::6].astype(float); return a[a.max(1)>20]
def s(P,d,L): return abs(np.exp(2j*np.pi*(P@d)/L).sum())**2/len(P)      # about 1 for points in no order
def best(P,d,L): return max(s(P,d/np.linalg.norm(d),l) for l in np.arange(L-.06,L+.061,.01))
P=pts(f[0]); print("points",len(P)); r=np.random.default_rng(1); Q=P+r.integers(-3,4,P.shape)
print("grid strength",[round(best(P,d,l)) for d,l in zip(D,per)]," points moved by up to 3 levels",[round(best(Q,d,l),1) for d,l in zip(D,per)])
V=r.normal(size=(300,3)); V/=np.linalg.norm(V,axis=1)[:,None]; G=D/np.linalg.norm(D,axis=1)[:,None]; a=np.degrees(np.arccos(np.clip(abs(V@G.T).max(1),0,1))); z=np.array([s(P,v,4.965) for v in V])
print("same period, 300 random directions: middle %.1f; highest at"%np.median(z),[(round(float(z[k])),"%.1f degrees from a grid direction"%a[k]) for k in np.argsort(-z)[:4]],"; highest more than 5 degrees away %.1f"%z[a>5].max())
