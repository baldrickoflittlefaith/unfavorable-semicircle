"""Step 0d: how many different marks, and how common?   PY -B analysis/bar-marks/step0d.py WORK > analysis/bar-marks/step0d.txt   (writes WORK/marks.npz for the own videos)"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; W=sys.argv[1]
s=strip(np.load(f"{W}/brother.y.npy",mmap_mode="r")); i=full(s); c=cells(s[i]); cen7=np.load(W+"/shapes.npy"); sh=near(c[:,:,[1,3]],cen7)
def fit(k,seeds=12):
    "marks and what the mark before does to each pixel, in turn"
    lab=sh; m=len(cen7); x=c[:,1:9].reshape(-1,4); r=None
    for turn in range(8):
        prev=lab[:,0:8].ravel(); own=lab[:,1:9].ravel(); T=np.zeros((m,4)); S=np.zeros((m,4))
        for _ in range(10):
            for u in range(m): T[u]=(x-S[prev])[own==u].mean(0) if (own==u).any() else T[u]
            for u in range(m): S[u]=(x-T[own])[prev==u].mean(0) if (prev==u).any() else 0
            S-=S.mean(0)
        y=c.copy(); y[:,1:]-=S[lab[:,:9]]; v=y[:,1:9].reshape(-1,4)
        if turn==0: r=min((kmeans2(v,k,minit="++",seed=z,iter=60)[0] for z in range(seeds)),key=lambda q:((v[:,None]-q)**2).sum(-1).min(1).sum())
        else: r=kmeans2(v,r,minit="matrix",iter=30)[0]
        lab=near(y,r); m=k
    d=np.sqrt(((y-r[lab])**2).sum(-1))[:,1:9]; return r,S,lab,d
for k in(8,9,10,11,12):
    r,S,lab,d=fit(k); n=np.bincount(lab[:,1:9].ravel(),minlength=k)/lab[:,1:9].size; g=np.sqrt(((r[:,None]-r)**2).sum(-1))+1e9*np.eye(k)
    print(f"{k} groups: shares",np.sort(n)[::-1].round(3).tolist(),f"largest/smallest {n.max()/max(n.min(),1e-9):.2f}; distance of a cell from its group, median {np.median(d):.1f}, 95% {np.quantile(d,.95):.1f}; nearest groups {g.min():.1f} apart; L 1 to 7 apart",link(lab,k).round(1).tolist(),"+-",spread(lab,k).round(1).tolist(),flush=True)
    if k==10:
        np.savez(W+"/marks.npz",T=r,S=S); print("   levels (upper left, upper right, lower left, lower right) and share:",[(q.round().astype(int).tolist(),round(float(w),3)) for q,w in zip(r,n)]); print("   shift by the mark before, same order:",S.round().astype(int).tolist()); e=lab[:,1:9].size*.1; print("   chi squared of the ten counts against equal counts, 9 degrees of freedom:",round(float(((n*lab[:,1:9].size-e)**2/e).sum()),1)); print("   residual spread of the four pixels:",(c[:,1:9]-r[lab[:,1:9]]-S[lab[:,0:8]]).std((0,1)).round(1).tolist())
