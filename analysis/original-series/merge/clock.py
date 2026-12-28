"""Which clock orders the videos best, and does elapsed time tell how many pixels went by? Run: nice python3 -I analysis/original-series/merge/clock.py > analysis/original-series/merge/clock.txt
Uses the colours used once in each opening. 7a and 7b are the same pixels, so if time told us about losses, a stretch that took long in 7a would hold more pixels of 7b."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+"/../parts")
from overlap import *
rng=np.random.default_rng(1)
def pairs(ka,kb):
    a=sorted(A,key=ka); b=sorted(B[:420],key=kb); ya=[tuple(r["rgb"]) for r in a]; yb=[tuple(r["rgb"]) for r in b]; ca,cb=C.Counter(ya),C.Counter(yb)
    return a,b,np.array(sorted((ya.index(c),yb.index(c)) for c in ca if ca[c]==1 and cb[c]==1 and all7[c]<=12 and yb.index(c)<300))
K={"file time":lambda r:r["file"],"upload time":lambda r:r["up"],"earlier of the two":lambda r:min(r["file"]-6,r["up"]),"later of the two":lambda r:max(r["file"]-6,r["up"]),"average":lambda r:r["file"]+r["up"]}
for k,f_ in K.items():
    a,b,p=pairs(f_,f_); r=p[:,1]-curve(p)[p[:,0]]; inv=np.mean([(p[i,1]>p[j,1]) for i in range(len(p)) for j in range(i+1,len(p)) if p[j,0]-p[i,0]<=40]); print(f"{k}: {len(p)} pairs, half within {np.median(abs(r)):.1f} places, 80% within {np.percentile(abs(r),80):.0f}; pairs up to 40 apart in the wrong order {inv:.0%}")
# clock: cut both runs at the same points of the picture (every 27 videos of 7a, by the smooth path)
ta=np.array([r["file"] for r in A],float); tb=np.array([r["file"] for r in B[:400]],float)
for n in (6,8,10):
    c=np.linspace(0,269,n+1); cb=np.interp(c,np.arange(270),F); at=lambda t,q:np.interp(q,np.arange(len(t)),t)
    dA,dB=np.diff(at(ta,c)),np.diff(at(tb,cb)); nA,nB=np.diff(c),np.diff(cb)
    lo=lambda x,y:np.corrcoef(np.log(x),np.log(y))[0,1]; r=lo(dA,dB); q=lo(dA,nB)
    pr=np.mean([lo(dA,rng.permutation(nB))>=q for _ in range(4000)]); pt=np.mean([lo(dA,rng.permutation(dB))>=r for _ in range(4000)])
    print(f"{n} stretches: seconds in 7a {dA.round().astype(int).tolist()}, in 7b {dB.round().astype(int).tolist()}, videos of 7b {nB.round().astype(int).tolist()}. 7a seconds against 7b seconds r={r:+.2f} (luck {pt:.0%}); against 7b videos r={q:+.2f} (luck {pr:.0%})")
print(f"whole opening: 7a {ta[-1]-ta[0]:.0f} s for 270 videos, 7b {np.interp(F[-1],np.arange(400),tb)-tb[0]:.0f} s for {F[-1]+1:.0f}")
t=np.array([r["file"] for r in B],float); d=np.diff(t); act=d[d<1200].sum(); print(f"7b: {t[-1]-t[0]:.0f} s in all, {act:.0f} without pauses over 20 minutes; {act/len(B):.1f} s a video, against {(np.interp(F[-1],np.arange(400),tb)-tb[0])/(F[-1]+1):.1f} in the opening")
for i in range(0,len(B),700): z=d[i:i+700]; print(f"  from {i}: {z[z<1200].sum()/len(z):.1f} s a video, middle {np.median(z):.0f}")
